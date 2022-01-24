import numpy as np


def optimize_kills_on_y_x_and_z(initial_mask, index_grid, z_y_x_spacing, nb_slice_desired, theoretical_slice,
                                thoeritical_x, theoretical_y, calcification_mask, r, h):
    """
    This method verifies if the cylinder mask covers a bigger volume of the source if
    we move it by one voxel in the x and/or the y axis

    :param initial_mask:
    :param nb_slice_desired:
    :param theoretical_slice:
    :param thoeritical_x:
    :param theoretical_y:
    :return:
    """
    d_sqared = ((index_grid[1] - thoeritical_x) * z_y_x_spacing[2]) ** 2 + (
            (index_grid[0] - theoretical_y) * z_y_x_spacing[1]) ** 2

    min_z, max_z, kills = optimize_kills_on_number_of_slices(initial_mask, d_sqared < 25, nb_slice_desired,
                                                             theoretical_slice)
    for i in range(-1, 2):
        for j in range(-1, 2):
            test_d_sqared = ((index_grid[1] - thoeritical_x + i) * z_y_x_spacing[2]) ** 2 + (
                    (index_grid[0] - theoretical_y + j) * z_y_x_spacing[1]) ** 2
            t_min_z, t_max_z, t_kills = optimize_kills_on_number_of_slices(calcification_mask,
                                                                           test_d_sqared < r ** 2, h,
                                                                           theoretical_slice)
            if t_kills > kills:
                min_z, max_z, kills = t_min_z, t_max_z, t_kills
                d_sqared = test_d_sqared

    return min_z, max_z, d_sqared


def optimize_kills_on_number_of_slices(initial_mask: np.ndarray, slice_mask: np.ndarray,
                                       nb_slice_desired: int, theoretical_slice: int):
    """
    This method verifies if the cylinder mask covers a bigger volume of the source if
    we raise or lower the mask of one voxel

    :param initial_mask:
    :param slice_mask:
    :param nb_slice_desired:
    :param theoretical_slice:
    :return:
    """
    stack_of_slices = slice_mask.copy()
    for i in range(0, nb_slice_desired - 1):
        stack_of_slices = np.hstack([stack_of_slices, slice_mask])
    pm = int((nb_slice_desired - 1) / 2)
    assert nb_slice_desired == initial_mask[theoretical_slice - pm: theoretical_slice + pm + 1, :, :].shape[0]
    kills_centered = initial_mask[theoretical_slice - pm: theoretical_slice + pm + 1, :, :].sum()
    chosen_center = theoretical_slice
    for i in range(-1, 2):
        offset_kills = initial_mask[i + theoretical_slice - pm: i + theoretical_slice + pm + 1, :, :].sum()
        if offset_kills > kills_centered:
            chosen_center = theoretical_slice + i
            kills_centered = offset_kills

    return chosen_center - pm, chosen_center + pm + 1, kills_centered