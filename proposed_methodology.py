"""
PROPOSED METHODOLOGY: CNN-Based Adaptive Pixel Selection + AES-128 + LSB

This file orchestrates the complete embedding and extraction process for the proposed approach.
All encryption keys (AES key and IV) are stored inside the stego image metadata for dynamic retrieval.
"""
import time
import numpy as np
import json
from helpers.image_utils import load_grayscale_image, save_grayscale_image, bytes_to_binary, binary_to_bytes, load_text_file, save_text_file
from helpers.aes import generate_aes_key, generate_aes_iv, encrypt_aes_cbc, decrypt_aes_cbc_utf8
from helpers.lsb import embed_bits_lsb, extract_bits_lsb
from helpers.metadata import create_metadata_proposed, parse_metadata, embed_metadata_lsb, extract_metadata_lsb, get_metadata_capacity_pixels
from helpers.cnn import load_resnet18_pretrained, preprocess_image_cnn, extract_feature_map, create_adaptive_pixel_mask, get_safe_pixel_coordinates
from helpers.metrics import calculate_all_metrics, print_metrics


class ProposedMethodology:
    """Proposed steganography method: CNN + AES-128 + LSB"""

    def __init__(self):
        self.model_name = "Proposed"
        self.description = "CNN-Based Adaptive Pixel Selection + AES-128 + LSB"

    def embed(self, cover_image_path: str, secret_text: str, output_dir: str = "output/proposed") -> dict:
        """
        Embed secret data into cover image.

        All encryption keys are stored IN the stego image metadata for dynamic retrieval.
        Only the stego image is needed for extraction - no manual keys required!

        Parameters:
            cover_image_path (str): Path to cover image
            secret_text (str): Secret text to embed
            output_dir (str): Directory to save outputs

        Returns:
            dict: Experiment results with metrics
        """
        start_time = time.time()

        # Load cover image
        cover_image = load_grayscale_image(cover_image_path)
        h, w = cover_image.shape
        total_pixels = h * w

        # Generate encryption key and IV
        aes_key = generate_aes_key()
        aes_iv = generate_aes_iv()

        # Encrypt secret
        ciphertext, _ = encrypt_aes_cbc(secret_text, aes_key, aes_iv)

        # Create metadata with key and IV stored inside
        metadata = create_metadata_proposed(len(ciphertext), aes_key, aes_iv)

        # Load CNN and extract features
        cnn_model = load_resnet18_pretrained()
        image_tensor = preprocess_image_cnn(cover_image)
        feature_map = extract_feature_map(cnn_model, image_tensor)

        # Create adaptive pixel mask
        mask = create_adaptive_pixel_mask(feature_map, (h, w), threshold_type='mean')

        # Get pixel coordinates
        all_safe_pixels = get_safe_pixel_coordinates(mask)
        metadata_pixels = all_safe_pixels[:get_metadata_capacity_pixels()]
        data_pixels = all_safe_pixels[get_metadata_capacity_pixels():]

        # Calculate capacity
        payload_bits = len(ciphertext) * 8
        available_data_pixels = len(data_pixels)

        if payload_bits > available_data_pixels:
            raise ValueError(
                f"Insufficient capacity.\n"
                f"Payload: {payload_bits} bits\n"
                f"Available: {available_data_pixels} pixels"
            )

        # Embed metadata (includes AES key and IV)
        stego_image = embed_metadata_lsb(cover_image, metadata, metadata_pixels)

        # Embed secret data
        binary_payload = bytes_to_binary(ciphertext)
        stego_image = embed_bits_lsb(stego_image, data_pixels, binary_payload)

        # Calculate metrics
        metrics = calculate_all_metrics(cover_image, stego_image)

        # Calculate statistics
        modified_pixels = np.sum(
            np.abs(cover_image.astype(int) - stego_image.astype(int)) > 0
        )

        elapsed_time = time.time() - start_time

        # Save outputs
        save_grayscale_image(f"{output_dir}/stego.png", stego_image)
        save_text_file(f"{output_dir}/extracted_secret.txt", secret_text)

        results = {
            'model': self.model_name,
            'cover_image': cover_image,
            'stego_image': stego_image,
            'secret_text': secret_text,
            'ciphertext_size': len(ciphertext),
            'metrics': metrics,
            'pixel_selection': {
                'total_pixels': total_pixels,
                'safe_pixels': np.sum(mask == 1),
                'protected_pixels': np.sum(mask == 0),
                'metadata_pixels': len(metadata_pixels),
                'data_pixels': len(data_pixels),
                'modified_pixels': int(modified_pixels),
                'modification_ratio': float(modified_pixels / total_pixels * 100),
            },
            'payload': {
                'payload_size_bytes': len(ciphertext),
                'payload_size_bits': payload_bits,
                'total_bits_embedded': len(metadata_pixels) + payload_bits,
            },
            'execution_time': elapsed_time,
        }

        return results

    def extract(self, stego_image_path: str, output_dir: str = "output/proposed") -> dict:
        """
        Extract secret data from stego image.

        FULLY DYNAMIC: Only the stego image is needed!
        AES key and IV are automatically extracted from metadata.

        Parameters:
            stego_image_path (str): Path to stego image
            output_dir (str): Directory to save outputs

        Returns:
            dict: Extracted data
        """
        start_time = time.time()

        # Load stego image
        stego_image = load_grayscale_image(stego_image_path)
        h, w = stego_image.shape

        # Load CNN and extract features
        cnn_model = load_resnet18_pretrained()
        image_tensor = preprocess_image_cnn(stego_image)
        feature_map = extract_feature_map(cnn_model, image_tensor)

        # Create adaptive pixel mask (must be identical to embedding)
        mask = create_adaptive_pixel_mask(feature_map, (h, w), threshold_type='mean')

        # Get pixel coordinates (must be identical to embedding)
        all_safe_pixels = get_safe_pixel_coordinates(mask)
        metadata_pixels = all_safe_pixels[:get_metadata_capacity_pixels()]

        # Extract metadata (contains AES key and IV!)
        metadata = extract_metadata_lsb(stego_image, metadata_pixels)
        meta_info = parse_metadata(metadata)

        # Extract AES key and IV from metadata (AUTOMATIC!)
        aes_key = meta_info['aes_key']
        aes_iv = meta_info['aes_iv']
        cipher_length = meta_info['cipher_length']

        # Get data pixels
        data_pixels = all_safe_pixels[get_metadata_capacity_pixels():]

        # Extract payload bits
        payload_bits = cipher_length * 8
        binary_payload = extract_bits_lsb(stego_image, data_pixels, payload_bits)

        # Convert binary to bytes
        ciphertext = binary_to_bytes(binary_payload)

        # Decrypt using extracted key and IV
        secret_text = decrypt_aes_cbc_utf8(ciphertext, aes_key, aes_iv)

        elapsed_time = time.time() - start_time

        # Save extracted secret
        save_text_file(f"{output_dir}/extracted_secret.txt", secret_text)

        results = {
            'model': self.model_name,
            'secret_text': secret_text,
            'execution_time': elapsed_time,
        }

        return results


def embed_proposed(cover_image_path: str, secret_text: str, output_dir: str = "output/proposed"):
    """Convenience function to embed using proposed methodology."""
    method = ProposedMethodology()
    results = method.embed(cover_image_path, secret_text, output_dir)
    return results


def extract_proposed(stego_image_path: str, output_dir: str = "output/proposed"):
    """Convenience function to extract using proposed methodology."""
    method = ProposedMethodology()
    results = method.extract(stego_image_path, output_dir)
    return results


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage:")
        print("  Embed:   python proposed_methodology.py embed <cover_image> <secret_file>")
        print("  Extract: python proposed_methodology.py extract <stego_image>")
        sys.exit(1)

    command = sys.argv[1]

    if command == "embed":
        if len(sys.argv) < 4:
            print("Error: python proposed_methodology.py embed <cover_image> <secret_file>")
            sys.exit(1)
        cover_img = sys.argv[2]
        secret_file = sys.argv[3]
        secret_text = load_text_file(secret_file)
        result = embed_proposed(cover_img, secret_text)
        print(f"✓ Embedded: output/proposed/stego.png")
        print(f"  PSNR: {result['metrics']['psnr']:.2f} dB")
        print(f"  SNR: {result['metrics']['snr']:.2f} dB")
        print(f"  SSIM: {result['metrics']['ssim']:.6f}")
        print(f"  Time: {result['execution_time']:.4f}s")

    elif command == "extract":
        if len(sys.argv) < 3:
            print("Error: python proposed_methodology.py extract <stego_image>")
            sys.exit(1)
        stego_img = sys.argv[2]
        result = extract_proposed(stego_img)
        print(f"✓ Extracted: {result['secret_text']}")
        print(f"  Time: {result['execution_time']:.4f}s")
        print(f"  Note: All metadata (AES key & IV) extracted automatically from stego image!")

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
