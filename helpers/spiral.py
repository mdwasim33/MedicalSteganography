"""
Spiral-based pixel selection for baseline (Alam et al. 2026 adaptation)
"""
import numpy as np


def generate_spiral_coordinates(height: int, width: int, start_pos: tuple = (0, 0)) -> np.ndarray:
    """
    Generate spiral pixel coordinates in a deterministic spiral pattern.

    Spiral starts from center and expands outward in a deterministic order.

    Parameters:
        height (int): Image height
        width (int): Image width
        start_pos (tuple): Starting position (unused, for compatibility)

    Returns:
        np.ndarray: Array of (row, col) coordinates in spiral order
    """
    center_row, center_col = height // 2, width // 2

    spiral_coords = []
    visited = set()

    max_radius = max(height, width)

    for layer in range(max_radius):
        # Top row (left to right)
        row = center_row - layer
        if 0 <= row < height:
            for col in range(max(0, center_col - layer), min(width, center_col + layer + 1)):
                coord = (row, col)
                if coord not in visited:
                    visited.add(coord)
                    spiral_coords.append(coord)

        # Right column (top to bottom, excluding top corner)
        col = center_col + layer
        if 0 <= col < width:
            for row in range(max(0, center_row - layer + 1), min(height, center_row + layer + 1)):
                coord = (row, col)
                if coord not in visited:
                    visited.add(coord)
                    spiral_coords.append(coord)

        # Bottom row (right to left, excluding right corner)
        row = center_row + layer
        if 0 <= row < height:
            for col in range(min(width - 1, center_col + layer - 1), max(-1, center_col - layer - 1), -1):
                coord = (row, col)
                if coord not in visited:
                    visited.add(coord)
                    spiral_coords.append(coord)

        # Left column (bottom to top, excluding both corners)
        col = center_col - layer
        if 0 <= col < width:
            for row in range(min(height - 1, center_row + layer - 1), max(-1, center_row - layer - 1), -1):
                coord = (row, col)
                if coord not in visited:
                    visited.add(coord)
                    spiral_coords.append(coord)

    return np.array(spiral_coords, dtype=np.int32)
