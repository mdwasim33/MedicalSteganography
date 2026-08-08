# Medical Image Steganography: Comparison Study

A clean, minimal research project comparing two image steganography methodologies for embedding and extracting data from medical images.

## Project Overview

This project implements and compares **two distinct steganography approaches**:

1. **Proposed Methodology**: CNN-based adaptive pixel selection + AES-128 encryption + LSB embedding
2. **Existing Methodology**: CNN + Spiral pixel ordering + LSB embedding (no encryption)

## Project Structure

```
project/
├── proposed_methodology.py          # Proposed method (CNN + AES-128 + LSB)
├── existing_methodology.py          # Existing method (CNN + Spiral + LSB)
├── comparison.py                    # Compare both methodologies
├── helpers/                         # Reusable utility modules
│   ├── image_utils.py              # Image I/O
│   ├── aes.py                      # AES-128 encryption
│   ├── lsb.py                      # LSB embedding
│   ├── metadata.py                 # Dynamic metadata storage
│   ├── cnn.py                      # ResNet18 feature extraction
│   ├── spiral.py                   # Spiral pixel ordering
│   └── metrics.py                  # Quality metrics
├── input/                          # Input resources
│   ├── cover_image.png
│   └── secret.txt
├── output/                         # Generated outputs
│   ├── proposed/
│   └── existing/
├── requirements.txt
└── README.md
```

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Compare Both Methodologies

```bash
python comparison.py input/cover_image.png input/secret.txt
```

This generates:
- Embedded stego images in `output/proposed/` and `output/existing/`
- Extracted secrets
- Comprehensive metrics: PSNR, SNR, SSIM, MSE, MAE, execution times
- JSON report: `output/comparison_results.json`

## Methodology Overview

### Proposed Methodology (CNN + AES-128 + LSB)

**Features:**
- ✓ AES-128 CBC encryption
- ✓ Dynamic retrieval (key stored in stego image)
- ✓ CNN-based adaptive pixel selection
- ✓ High security and imperceptibility
- ✓ Only the stego image needed for extraction (no manual key input)

**Architecture:**
```
Secret Text
  ↓
AES-128 Encrypt (key + IV)
  ↓
Metadata (header + key + IV stored in stego)
  ↓
Cover Image → ResNet18 CNN → Feature Map
  ↓
Adaptive Pixel Selection (low-activation pixels)
  ↓
LSB Embed (metadata + encrypted secret)
  ↓
Stego Image
```

### Existing Methodology (CNN + Spiral + LSB)

**Features:**
- ✓ Deterministic spiral ordering
- ✓ CNN-based pixel suitability assessment
- ✓ No encryption (direct embedding)
- ✓ Baseline for comparative evaluation

**Architecture:**
```
Secret Text (plain, unencrypted)
  ↓
Cover Image → ResNet18 CNN → Feature Map
  ↓
CNN Pixel Selection + Spiral Ordering
  ↓
LSB Embed (direct data embedding)
  ↓
Stego Image
```

## Core Algorithms

### Pixel Selection

Both methods use **CNN-based adaptive selection**:
1. Load pretrained ResNet18 (ImageNet weights)
2. Extract features from layer4
3. Average across channels → (224×224) feature map
4. Normalize to [0-255]
5. Resize to original image dimensions
6. Create mask: pixels with activation < mean(features) marked as "safe"

**Proposed Method:** Uses pixels directly as selected
**Existing Method:** Orders selected pixels using deterministic spiral pattern

### LSB Embedding

Both methods embed 1 bit per pixel in LSB (bit 0):
- **Embedding:** Clear LSB, set to new bit value
- **Extraction:** Read LSB from pixel
- **Deterministic:** Identical pixel ordering ensures reproducible extraction

### Encryption (Proposed Only)

- **Algorithm:** AES-128 CBC
- **Key:** 16-byte random key
- **IV:** 16-byte random initialization vector
- **Padding:** PKCS7
- **Storage:** Key and IV stored in stego image metadata (36 bytes)

## Usage Examples

### Option 1: Run PROPOSED Method Only

**Python Script:**
```python
from proposed_methodology import embed_proposed, extract_proposed

# Embed secret into cover image
print("🔒 Embedding with PROPOSED method...")
embed_result = embed_proposed(
    cover_image_path="input/cover_image.png",
    secret_text="Your secret message here",
    output_dir="output/proposed"
)
print(f"✓ Stego image saved: output/proposed/stego.png")
print(f"  PSNR: {embed_result['metrics']['psnr']:.2f} dB")
print(f"  Time: {embed_result['execution_time']:.4f}s")

# Extract secret from stego image (NO keys needed!)
print("\n🔓 Extracting from stego image...")
extract_result = extract_proposed(
    stego_image_path="output/proposed/stego.png",
    output_dir="output/proposed"
)
print(f"✓ Extracted: {extract_result['secret_text']}")
```

**Command Line:**
```bash
python << 'EOF'
from proposed_methodology import embed_proposed, extract_proposed

# Embed
embed_result = embed_proposed("input/cover_image.png", "Secret text")
print(f"✓ Embedded | PSNR: {embed_result['metrics']['psnr']:.2f} dB")

# Extract
extract_result = extract_proposed("output/proposed/stego.png")
print(f"✓ Extracted: {extract_result['secret_text']}")
EOF
```

---

### Option 2: Run EXISTING Method Only

**Python Script:**
```python
from existing_methodology import embed_existing, extract_existing

# Embed secret into cover image
print("📝 Embedding with EXISTING method (CNN + Spiral)...")
embed_result = embed_existing(
    cover_image_path="input/cover_image.png",
    secret_text="Your secret message here",
    output_dir="output/existing"
)
print(f"✓ Stego image saved: output/existing/stego.png")
print(f"  PSNR: {embed_result['metrics']['psnr']:.2f} dB")
print(f"  Time: {embed_result['execution_time']:.4f}s")

# Extract secret from stego image (need to know length)
secret_length = len("Your secret message here".encode('utf-8'))
print(f"\n📖 Extracting from stego image...")
extract_result = extract_existing(
    stego_image_path="output/existing/stego.png",
    secret_length_bytes=secret_length,
    output_dir="output/existing"
)
print(f"✓ Extracted: {extract_result['secret_text']}")
```

**Command Line:**
```bash
python << 'EOF'
from existing_methodology import embed_existing, extract_existing

# Embed
embed_result = embed_existing("input/cover_image.png", "Secret text")
print(f"✓ Embedded | PSNR: {embed_result['metrics']['psnr']:.2f} dB")

# Extract (note: existing method requires knowing the secret length)
extract_result = extract_existing("output/existing/stego.png", 11)  # 11 = len("Secret text")
print(f"✓ Extracted: {extract_result['secret_text']}")
EOF
```

---

### Option 3: Compare BOTH Methods

**Command Line:**
```bash
python comparison.py input/cover_image.png input/secret.txt
```

This runs both methods and generates:
- ✓ Formatted comparison table (PSNR, SNR, SSIM, MSE, MAE)
- ✓ Execution time comparison
- ✓ Payload and modification statistics
- ✓ Winner by metric
- ✓ JSON report: `output/comparison_results.json`

---

### Complete Example Workflow

**Setup:**
```bash
# Install dependencies
pip install -r requirements.txt

# Prepare input
echo "Patient ID: MR-12345, Diagnosis: Pneumonia" > input/secret.txt
cp your_xray_image.png input/cover_image.png
```

**Run Proposed Method:**
```bash
python << 'EOF'
from proposed_methodology import embed_proposed, extract_proposed

# Step 1: Embed
result = embed_proposed("input/cover_image.png", 
                       open("input/secret.txt").read())
print(f"Embedded successfully!")
print(f"  Stego: output/proposed/stego.png")
print(f"  PSNR: {result['metrics']['psnr']:.2f} dB")
print(f"  Modified pixels: {result['pixel_selection']['modified_pixels']}")

# Step 2: Extract
secret = extract_proposed("output/proposed/stego.png")
print(f"\nExtracted: {secret['secret_text']}")
EOF
```

**Run Existing Method:**
```bash
python << 'EOF'
from existing_methodology import embed_existing, extract_existing

# Step 1: Embed
result = embed_existing("input/cover_image.png", 
                       open("input/secret.txt").read())
print(f"Embedded successfully!")
print(f"  Stego: output/existing/stego.png")
print(f"  PSNR: {result['metrics']['psnr']:.2f} dB")

# Step 2: Extract
length = len(open("input/secret.txt").read().encode('utf-8'))
secret = extract_existing("output/existing/stego.png", length)
print(f"\nExtracted: {secret['secret_text']}")
EOF
```

**Compare Both:**
```bash
python comparison.py input/cover_image.png input/secret.txt
```

---

### Python API Reference

**Proposed Method:**
```python
from proposed_methodology import ProposedMethodology

method = ProposedMethodology()

# Embed
result = method.embed(
    cover_image_path="input/cover_image.png",
    secret_text="Your secret",
    output_dir="output/proposed"
)
# result contains: stego_image, metrics, pixel_selection, payload, execution_time

# Extract
result = method.extract(
    stego_image_path="output/proposed/stego.png",
    output_dir="output/proposed"
)
# result contains: secret_text, execution_time
```

**Existing Method:**
```python
from existing_methodology import ExistingMethodology

method = ExistingMethodology()

# Embed
result = method.embed(
    cover_image_path="input/cover_image.png",
    secret_text="Your secret",
    output_dir="output/existing"
)
# result contains: stego_image, metrics, pixel_selection, payload, execution_time

# Extract (requires knowing secret length)
result = method.extract(
    stego_image_path="output/existing/stego.png",
    secret_length_bytes=11,
    output_dir="output/existing"
)
# result contains: secret_text, execution_time
```

## Evaluation Metrics

### Quality Metrics

| Metric | Formula | Range | Better | Interpretation |
|--------|---------|-------|--------|-----------------|
| **PSNR** | 20·log₁₀(255/√MSE) | 0-∞ | Higher | >50 dB = imperceptible |
| **SNR** | 10·log₁₀(Signal/Noise) | 0-∞ | Higher | Signal-to-noise ratio |
| **SSIM** | Structural similarity | -1 to 1 | Closer to 1 | Perceptual similarity |
| **MSE** | Mean(diff²) | 0-65025 | Lower | Squared error magnitude |
| **MAE** | Mean(\|diff\|) | 0-255 | Lower | Average pixel difference |
| **RMSE** | √MSE | 0-255 | Lower | Root of squared error |
| **MMD** | Mean(\|diff\|) | 0-255 | Lower | Mean magnitude difference |

### Performance Metrics

- **Embedding Time:** Seconds to embed secret
- **Extraction Time:** Seconds to extract secret
- **Modification Ratio:** Percentage of pixels modified
- **Payload Capacity:** Maximum embeddable data size
- **Extraction Success:** Whether extracted secret matches original

## Key Differences

| Feature | Proposed | Existing |
|---------|----------|----------|
| **Encryption** | AES-128 CBC | None |
| **Key Storage** | Inside stego image | N/A |
| **Pixel Selection** | CNN adaptive | CNN + Spiral |
| **Extraction Type** | Fully dynamic | Requires secret length |
| **Security Level** | High | Low |
| **Capacity** | Higher (with encryption) | Higher (no metadata) |
| **Complexity** | Complex | Simple |
| **Determinism** | Deterministic | Deterministic |

## Technical Details

### Image Requirements

- **Format:** PNG (lossless)
- **Color Space:** Grayscale (8-bit uint8)
- **Size:** ≥224×224 pixels (for ResNet18)
- **Data Type:** uint8 [0-255]

### Metadata Structure (Proposed Only)

```
Offset  Size  Field
------  ----  -----
0       2     Magic header ("MD")
2       2     Cipher length (uint16 BE)
4       16    AES-128 key
20      16    AES-128 IV
------  ----
Total:  36 bytes
```

### Embedding Capacity

- **Metadata pixels:** 36 (fixed, for key/IV storage)
- **Data pixels:** Remaining CNN-selected pixels
- **Total embeddable:** ~40-50% of total pixels (typical)

## References

- **ResNet18:** He et al. (2016) "Deep Residual Learning for Image Recognition"
- **Existing Method:** Alam et al. (2026) "Video Steganography" (adapted for images)
- **Metrics:** Huynh-Thu & Ghanbari (2008) for SSIM; Wang & Bovik (2004) for MSE/PSNR

## Requirements

- Python 3.8+
- opencv-python
- numpy
- torch & torchvision
- pycryptodome
- scikit-image
- scipy
- Pillow

See `requirements.txt` for exact versions.

## Notes

- All feature maps extracted from ResNet18 layer4
- LSB embedding uses only bit 0 (least significant bit)
- Both methods are deterministic and reproducible
- Image preprocessing normalizes features to [0-255]
- Metadata always stored in first 36 embeddable pixels
- Proposed method requires only stego image for extraction
- Existing method requires knowing secret length for extraction

## Authors

Medical Image Steganography Research Project

## License

Research use only
