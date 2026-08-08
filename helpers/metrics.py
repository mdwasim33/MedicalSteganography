"""
Image quality metrics for steganography evaluation
"""
import math
import numpy as np
from skimage.metrics import structural_similarity as ssim_func


def calculate_mse(original: np.ndarray, stego: np.ndarray) -> float:
    """Mean Squared Error"""
    mse = np.mean(
        (original.astype(np.float64) - stego.astype(np.float64)) ** 2
    )
    return mse


def calculate_rmse(original: np.ndarray, stego: np.ndarray) -> float:
    """Root Mean Squared Error"""
    mse = calculate_mse(original, stego)
    return np.sqrt(mse)


def calculate_mae(original: np.ndarray, stego: np.ndarray) -> float:
    """Mean Absolute Error"""
    mae = np.mean(
        np.abs(
            original.astype(np.float64) - stego.astype(np.float64)
        )
    )
    return mae


def calculate_psnr(original: np.ndarray, stego: np.ndarray) -> float:
    """
    Peak Signal-to-Noise Ratio (dB)

    Formula: PSNR = 20 * log10(MAX / sqrt(MSE))
    For 8-bit images: MAX = 255
    """
    mse = calculate_mse(original, stego)

    if mse == 0:
        return float('inf')

    max_value = 255.0
    psnr = 20 * math.log10(max_value / math.sqrt(mse))

    return psnr


def calculate_snr(original: np.ndarray, stego: np.ndarray) -> float:
    """
    Signal-to-Noise Ratio (dB)

    Formula: SNR = 10 * log10(Signal_Power / Noise_Power)
    """
    signal_power = np.sum(original.astype(np.float64) ** 2)
    noise_power = np.sum(
        (original.astype(np.float64) - stego.astype(np.float64)) ** 2
    )

    if noise_power == 0:
        return float('inf')

    snr = 10 * math.log10(signal_power / noise_power)

    return snr


def calculate_ssim(original: np.ndarray, stego: np.ndarray, data_range: int = 255) -> float:
    """
    Structural Similarity Index (SSIM)

    Range: [-1, 1], where 1 means identical images
    """
    ssim_value, _ = ssim_func(
        original,
        stego,
        full=True,
        data_range=data_range
    )
    return ssim_value


def calculate_mmd(original: np.ndarray, stego: np.ndarray) -> float:
    """Mean Magnitude of Difference (absolute)"""
    mmd = np.mean(
        np.abs(
            original.astype(np.float64) - stego.astype(np.float64)
        )
    )
    return mmd


def calculate_all_metrics(original: np.ndarray, stego: np.ndarray) -> dict:
    """Calculate all quality metrics."""
    metrics = {
        'mse': calculate_mse(original, stego),
        'rmse': calculate_rmse(original, stego),
        'mae': calculate_mae(original, stego),
        'psnr': calculate_psnr(original, stego),
        'snr': calculate_snr(original, stego),
        'ssim': calculate_ssim(original, stego),
        'mmd': calculate_mmd(original, stego),
    }
    return metrics


def print_metrics(metrics: dict, label: str = ""):
    """Print metrics in a formatted way."""
    if label:
        print(f"\n{label}")
    print("=" * 50)
    print(f"PSNR:  {metrics['psnr']:.4f} dB")
    print(f"SNR:   {metrics['snr']:.4f} dB")
    print(f"SSIM:  {metrics['ssim']:.6f}")
    print(f"MSE:   {metrics['mse']:.6f}")
    print(f"RMSE:  {metrics['rmse']:.6f}")
    print(f"MAE:   {metrics['mae']:.6f}")
    print(f"MMD:   {metrics['mmd']:.6f}")
    print("=" * 50)
