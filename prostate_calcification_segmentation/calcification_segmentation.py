import numpy as np
from dicom_rt_context_extractor.storage_objects.rt_plan_storage_classes import LDRBrachyPlan
from dicom_rt_context_extractor.utils.search_instance_and_convert_coord_in_pixel import \
    convert_real_coord_to_pixel_coord

from prostate_calcification_segmentation.masking_optimization import optimize_kills_on_y_x_and_z


def segmenting_calcification(plan: LDRBrachyPlan, r: float, study_folder: str, hu_threshold=348,
                             h: float = 3) -> np.ndarray:
    """
    First version of the calcification segmentation algorithm. It is incomplete and will
    most likely be modified in the futere.

    This method first uses cylindrical mask to remove all the sources from the CT. To do so,
    this method will try to optimize the removal of sources pixels by placing a cylinder mask of
    h = height and r = radius at each source position.

    Afterwards, calcifications are segmented by a threshold of 348 HU, this value was selected using
    the Ca (20%) density of 1.4480g/cm3 converted using the CT calibration curves for the test cases.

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
    calcification_mask = (hu_threshold < image) * masks

    index_grid = np.indices(calcification_mask[0, :, :].shape)
    for i in range(0, len(pos_in_pixels)):
        min_index, max_index, d_sqared = optimize_kills_on_y_x_and_z(calcification_mask, index_grid, z_y_x_spacing,
                                                                     5, pos_in_pixels[i, 2], pos_in_pixels[i, 0],
                                                                     pos_in_pixels[i, 1], calcification_mask, r, h)
        calcification_mask[min_index: max_index, :, :] = calcification_mask[min_index:max_index, :, :] * (
                r ** 2 < d_sqared)

    return calcification_mask.astype(bool)
