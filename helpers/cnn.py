"""
CNN-based pixel selection for steganography
"""
import cv2
import numpy as np
import torch
from torchvision import models, transforms


def load_resnet18_pretrained():
    """Load pretrained ResNet18 model."""
    model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
    model.eval()
    return model


def preprocess_image_cnn(image: np.ndarray, target_size: int = 224) -> torch.Tensor:
    """
    Preprocess grayscale image for CNN input.

    Parameters:
        image (np.ndarray): Grayscale image
        target_size (int): Target size for ResNet (default 224)

    Returns:
        torch.Tensor: Preprocessed image tensor (1, 3, 224, 224)
    """
    if len(image.shape) == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)

    transform = transforms.Compose([
        transforms.ToPILImage(),
        transforms.Resize((target_size, target_size)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    tensor = transform(image)
    return tensor.unsqueeze(0)


def extract_feature_map(model, image_tensor: torch.Tensor, layer: str = 'layer4') -> np.ndarray:
    """
    Extract feature map from CNN intermediate layer.

    Parameters:
        model: CNN model
        image_tensor (torch.Tensor): Preprocessed image tensor
        layer (str): Layer name to extract from (default 'layer4')

    Returns:
        np.ndarray: Feature map (height, width)
    """
    activation = {}

    def hook_fn(module, input, output):
        activation['feat'] = output.detach()

    layer_obj = getattr(model, layer)
    handle = layer_obj.register_forward_hook(hook_fn)

    with torch.no_grad():
        model(image_tensor)

    handle.remove()

    feature = activation['feat'][0]
    feature = torch.mean(feature, dim=0)
    feature = feature.cpu().numpy()

    feature = cv2.normalize(feature, None, 0, 255, cv2.NORM_MINMAX)
    feature = feature.astype(np.uint8)

    return feature


def create_adaptive_pixel_mask(feature_map: np.ndarray, original_shape: tuple, threshold_type: str = 'mean') -> np.ndarray:
    """
    Create binary mask for safe pixel selection based on feature map.

    Low feature activation = safer for embedding (low perceptual importance)

    Parameters:
        feature_map (np.ndarray): Feature map from CNN (224x224)
        original_shape (tuple): Original image shape (height, width)
        threshold_type (str): 'mean' or 'median'

    Returns:
        np.ndarray: Binary mask resized to original shape (1=safe, 0=protected)
    """
    if threshold_type == 'mean':
        threshold = np.mean(feature_map)
    elif threshold_type == 'median':
        threshold = np.median(feature_map)
    else:
        raise ValueError(f"Unknown threshold type: {threshold_type}")

    mask = np.where(feature_map < threshold, 1, 0).astype(np.uint8)

    mask_resized = cv2.resize(
        mask,
        (original_shape[1], original_shape[0]),
        interpolation=cv2.INTER_NEAREST
    )

    return mask_resized


def get_safe_pixel_coordinates(mask: np.ndarray, exclude_region_size: int = 0) -> np.ndarray:
    """
    Get all coordinates of safe pixels from mask.

    Parameters:
        mask (np.ndarray): Binary mask (1=safe, 0=protected)
        exclude_region_size (int): Number of pixels to exclude from start

    Returns:
        np.ndarray: Array of (row, col) coordinates where mask==1
    """
    safe_pixels = np.argwhere(mask == 1)

    if exclude_region_size > 0:
        flat_indices = safe_pixels[:, 0] * mask.shape[1] + safe_pixels[:, 1]
        valid_mask = flat_indices >= exclude_region_size
        safe_pixels = safe_pixels[valid_mask]

    return safe_pixels
