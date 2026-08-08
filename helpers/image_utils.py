"""
Image utility functions for steganography
"""
import os
import cv2
import struct
import numpy as np


def load_grayscale_image(image_path: str) -> np.ndarray:
    """Load image and convert to grayscale if needed."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"'{image_path}' not found")

    image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    if image is None:
        raise ValueError(f"Unable to read image from '{image_path}'")

    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return image


def save_grayscale_image(image_path: str, image: np.ndarray) -> bool:
    """Save grayscale image as PNG (lossless)."""
    os.makedirs(os.path.dirname(image_path), exist_ok=True)

    if image.dtype != np.uint8:
        image = np.clip(image, 0, 255).astype(np.uint8)

    success = cv2.imwrite(image_path, image)
    if not success:
        raise IOError(f"Failed to save image to '{image_path}'")

    return True


def load_text_file(file_path: str) -> str:
    """Load text from file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"'{file_path}' not found")

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        raise ValueError("Text file is empty")

    return text


def save_text_file(file_path: str, text: str) -> bool:
    """Save text to file."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)
    return True


def bytes_to_binary(data: bytes) -> str:
    """Convert bytes to binary string."""
    if not isinstance(data, (bytes, bytearray)):
        raise TypeError("Input must be bytes")
    return ''.join(format(byte, '08b') for byte in data)


def binary_to_bytes(binary_string: str) -> bytes:
    """Convert binary string to bytes."""
    if not binary_string:
        raise ValueError("Binary string is empty")
    if len(binary_string) % 8 != 0:
        raise ValueError("Binary length must be divisible by 8")

    return bytes(
        int(binary_string[i:i + 8], 2)
        for i in range(0, len(binary_string), 8)
    )


def get_image_info(image: np.ndarray) -> dict:
    """Get image information."""
    height, width = image.shape
    total_pixels = height * width

    return {
        'width': width,
        'height': height,
        'total_pixels': total_pixels,
        'dtype': image.dtype,
        'shape': image.shape
    }
