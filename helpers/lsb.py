"""
LSB (Least Significant Bit) embedding and extraction
"""
import numpy as np

LSB_PLANE = 0


def embed_bits_lsb(image: np.ndarray, pixel_coordinates: np.ndarray, binary_bits: str) -> np.ndarray:
    """
    Embed binary bits into selected pixels using LSB.

    Parameters:
        image (np.ndarray): Cover image (uint8)
        pixel_coordinates (np.ndarray): Array of (row, col) coordinates
        binary_bits (str): Binary string of '0' and '1' characters

    Returns:
        np.ndarray: Modified image with embedded bits
    """
    stego = image.copy().astype(np.int32)

    if len(binary_bits) > len(pixel_coordinates):
        raise ValueError(
            f"Not enough pixels for embedding.\n"
            f"Required: {len(binary_bits)}\n"
            f"Available: {len(pixel_coordinates)}"
        )

    for bit_char, (row, col) in zip(binary_bits, pixel_coordinates):
        bit = int(bit_char)

        pixel = int(stego[row, col]) & 0xFF
        pixel = pixel & 0xFE
        pixel = pixel | (bit & 0x01)

        stego[row, col] = pixel

    return np.clip(stego, 0, 255).astype(np.uint8)


def extract_bits_lsb(image: np.ndarray, pixel_coordinates: np.ndarray, num_bits: int) -> str:
    """
    Extract binary bits from selected pixels using LSB.

    Parameters:
        image (np.ndarray): Stego image (uint8)
        pixel_coordinates (np.ndarray): Array of (row, col) coordinates
        num_bits (int): Number of bits to extract

    Returns:
        str: Binary string
    """
    if num_bits > len(pixel_coordinates):
        raise ValueError(
            f"Cannot extract {num_bits} bits from {len(pixel_coordinates)} pixels"
        )

    bits = []
    for row, col in pixel_coordinates[:num_bits]:
        pixel = int(image[row, col])
        bit = (pixel >> LSB_PLANE) & 1
        bits.append(str(bit))

    return ''.join(bits)
