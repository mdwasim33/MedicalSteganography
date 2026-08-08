"""
DYNAMIC METADATA for Medical Image Steganography

KEY DESIGN: Everything needed for retrieval is stored IN the stego image!

Metadata Layout (36 bytes total):

PROPOSED METHOD:
  - Magic header (2 bytes): "MD" = Medical Data
  - Cipher length (2 bytes): uint16 big-endian
  - AES Key (16 bytes): STORED for automatic retrieval
  - AES IV (16 bytes): STORED for automatic retrieval

EXISTING METHOD:
  - Magic header (2 bytes): "EX" = Existing
  - Secret length (2 bytes): uint16 big-endian
  - Reserved (32 bytes): for future use
"""
import struct
import numpy as np
from helpers.lsb import embed_bits_lsb, extract_bits_lsb
from helpers.image_utils import bytes_to_binary, binary_to_bytes

MAGIC_HEADER_PROPOSED = b"MD"
MAGIC_HEADER_EXISTING = b"EX"
METADATA_SIZE = 36
METADATA_BITS = METADATA_SIZE * 8


def create_metadata_proposed(cipher_length: int, aes_key: bytes, aes_iv: bytes) -> bytes:
    """Create metadata for PROPOSED method (with AES keys)."""
    metadata = bytearray()
    metadata.extend(b"MD")  # Magic
    metadata.extend(struct.pack(">H", min(cipher_length, 65535)))  # Cipher length
    metadata.extend(aes_key)  # AES Key (16 bytes)
    metadata.extend(aes_iv)  # AES IV (16 bytes)
    return bytes(metadata)


def create_metadata_existing(secret_length: int) -> bytes:
    """Create metadata for EXISTING method (store secret length only)."""
    metadata = bytearray()
    metadata.extend(b"EX")  # Magic
    metadata.extend(struct.pack(">H", min(secret_length, 65535)))  # Secret length
    metadata.extend(b"\x00" * 32)  # Reserved
    return bytes(metadata)


def parse_metadata(metadata_bytes: bytes) -> dict:
    """Parse metadata and return info based on type."""
    if len(metadata_bytes) < METADATA_SIZE:
        raise ValueError(f"Metadata must be at least {METADATA_SIZE} bytes")

    magic = metadata_bytes[:2]
    index = 2

    if magic == b"MD":
        # PROPOSED METHOD
        cipher_length = struct.unpack(">H", metadata_bytes[index:index+2])[0]
        aes_key = metadata_bytes[index+2:index+18]
        aes_iv = metadata_bytes[index+18:index+34]

        return {
            'magic': b"MD",
            'method': 'proposed',
            'cipher_length': cipher_length,
            'aes_key': aes_key,
            'aes_iv': aes_iv,
        }

    elif magic == b"EX":
        # EXISTING METHOD
        secret_length = struct.unpack(">H", metadata_bytes[index:index+2])[0]

        return {
            'magic': b"EX",
            'method': 'existing',
            'secret_length': secret_length,
        }

    else:
        raise ValueError(f"Invalid metadata header: {magic}")


def embed_metadata_lsb(image: np.ndarray, metadata_bytes: bytes, metadata_pixel_coords: np.ndarray) -> np.ndarray:
    """Embed metadata into image using LSB."""
    if len(metadata_bytes) != METADATA_SIZE:
        raise ValueError(f"Metadata must be exactly {METADATA_SIZE} bytes")

    binary_metadata = bytes_to_binary(metadata_bytes)

    if len(binary_metadata) > len(metadata_pixel_coords):
        raise ValueError(
            f"Not enough pixels for metadata.\n"
            f"Required: {len(binary_metadata)} bits\n"
            f"Available: {len(metadata_pixel_coords)} pixels"
        )

    stego = embed_bits_lsb(image, metadata_pixel_coords, binary_metadata)
    return stego


def extract_metadata_lsb(image: np.ndarray, metadata_pixel_coords: np.ndarray) -> bytes:
    """Extract metadata from image using LSB."""
    binary_metadata = extract_bits_lsb(image, metadata_pixel_coords, METADATA_BITS)
    metadata_bytes = binary_to_bytes(binary_metadata)
    return metadata_bytes


def get_metadata_capacity_pixels() -> int:
    """Get number of pixels needed to store metadata."""
    return METADATA_BITS


# Keep old functions for backwards compatibility
def create_metadata(cipher_length: int, aes_key: bytes, aes_iv: bytes) -> bytes:
    """Create metadata (proposed method)."""
    return create_metadata_proposed(cipher_length, aes_key, aes_iv)
