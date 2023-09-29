# Copyright (C) 2023 Samuel Ouellet and Luc Beaulieu

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.

# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

import numpy as np
from dicom_rt_context_extractor.storage_objects.rt_plan_storage_classes import LDRBrachyPlan
from dicom_rt_context_extractor.utils.search_instance_and_convert_coord_in_pixel import \
    convert_real_coord_to_pixel_coord
from skimage.morphology import binary_erosion, binary_dilation


def segmenting_calcification(plan: LDRBrachyPlan, r: float, study_folder: str, hu_threshold=280,
                             h: float = 5.0, erosion_rounds=2) -> np.ndarray:
    """
    First version of the calcification segmentation algorithm. It is incomplete and will
    most likely be modified in the futere.

    This method first uses cylindrical mask to remove all the sources from the CT. To do so,
    this method will try to optimize the removal of sources pixels by placing a cylinder mask of
    h = height and r = radius at each source position.

    Afterwards, calcifications are segmented by a threshold of 348 HU, this value was selected using
    the Ca (10%) density of 1.25g/cm3 converted using the CT calibration curves for the test cases.

    :param erosion_rounds:
    :param hu_threshold:
    :param plan:
    :param h:
    :param r:
    :param study_folder:
    :return: The 3d mask associated with the calcification
    """
    if not plan.structures_are_built:
        plan.extract_structures(study_folder)

    z_y_x_spacing = plan.structures.z_y_x_spacing
    x_y_z_origin = plan.structures.x_y_z_origin
    x_y_rotation_vectors = plan.structures.x_y_z_rotation_vectors
    pos_in_pixels = convert_real_coord_to_pixel_coord(plan.list_of_sources[0].positions.copy(), z_y_x_spacing,
                                                      x_y_z_origin,
                                                      x_y_rotation_vectors)

    image, masks = plan.structures.get_specific_mask("prostate", "prostate").get_3d_mask_with_3d_image()
    initial_calcification_mask = (hu_threshold < image) * masks
    combined_mask = np.ones(initial_calcification_mask.shape)

    index_grid = np.indices(initial_calcification_mask.shape)
    for i in range(0, len(pos_in_pixels)):
        d = np.sqrt(
            ((index_grid[2] - pos_in_pixels[i][0]) * z_y_x_spacing[2]) ** 2 + (
                        (index_grid[1] - pos_in_pixels[i][1]) * z_y_x_spacing[1]) ** 2)
        h_grid = np.sqrt(((index_grid[0] - pos_in_pixels[i][2]) * z_y_x_spacing[0]) ** 2)
        combined_mask = combined_mask * ~((d < r) * (h_grid < h))

    with_masked_sources = combined_mask * initial_calcification_mask

    def erosion_and_dilatatin(matrix):
        erosioning = matrix
        for i in range(0, erosion_rounds):
            erosioning = binary_erosion(erosioning)
        dilatation = erosioning
        for i in range(0, erosion_rounds):
            dilatation = binary_dilation(dilatation)
        return dilatation

    erosion_with_dilatation = np.asarray(list(map(erosion_and_dilatatin, with_masked_sources)))

    return erosion_with_dilatation.astype(bool)
