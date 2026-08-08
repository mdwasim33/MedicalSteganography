# COMMANDS - Complete Guide to Run Project

## 📋 SETUP & INSTALLATION

### Step 1: Install Python Dependencies

```bash
pip3 install -r requirements.txt
```

Or with virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Prepare Input Files

Copy your cover image:
```bash
cp your_image.png input/cover_image.png
```

Create secret text file:
```bash
echo "Your secret message here" > input/secret.txt
```

Or edit manually:
```bash
nano input/secret.txt
```

---

## 🔒 PROPOSED METHOD (CNN + AES-128 + LSB)

**FULLY DYNAMIC:** Only need stego image for extraction!
- AES Key stored IN metadata ✓
- AES IV stored IN metadata ✓
- Secret length stored IN metadata ✓

### Embed Secret into Cover Image

```bash
python3 proposed_methodology.py embed input/cover_image.png input/secret.txt
```

**Output:**
- Stego image: `output/proposed/stego.png`
- Metrics: displayed in console

### Extract Secret from Stego Image (ONLY needs stego image!)

```bash
python3 proposed_methodology.py extract output/proposed/stego.png
```

**Output:**
- Extracted secret text displayed in console
- Extracted file: `output/proposed/extracted_secret.txt`
- ✓ NO manual keys needed!

---

## 📝 EXISTING METHOD (CNN + Spiral + LSB)

**FULLY DYNAMIC:** Only need stego image for extraction!
- Secret length stored IN metadata ✓

### Embed Secret into Cover Image

```bash
python3 existing_methodology.py embed input/cover_image.png input/secret.txt
```

**Output:**
- Stego image: `output/existing/stego.png`
- Metrics: displayed in console

### Extract Secret from Stego Image (ONLY needs stego image!)

```bash
python3 existing_methodology.py extract output/existing/stego.png
```

**Output:**
- Extracted secret text displayed in console
- Extracted file: `output/existing/extracted_secret.txt`
- ✓ NO secret length needed!

---

## ⚖️ COMPARE BOTH METHODS

Run both methods and compare results:

```bash
python3 comparison.py input/cover_image.png input/secret.txt
```

**Output:**
- Quality metrics comparison table
- Execution time comparison
- Winner by metric
- Full report: `output/comparison_results.json`

---

## 📂 VIEW OUTPUT FILES

### View Generated Stego Images

```bash
# Proposed method stego image
open output/proposed/stego.png

# Existing method stego image
open output/existing/stego.png
```

### View Extracted Secrets

```bash
# Proposed extracted secret
cat output/proposed/extracted_secret.txt

# Existing extracted secret
cat output/existing/extracted_secret.txt
```


---

## 🔄 COMPLETE WORKFLOW

### Full workflow - Test both methods:

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Prepare files
cp your_image.png input/cover_image.png
echo "Secret message" > input/secret.txt

# Run proposed
python3 proposed_methodology.py embed input/cover_image.png input/secret.txt
python3 proposed_methodology.py extract output/proposed/stego.png

# Run existing
python3 existing_methodology.py embed input/cover_image.png input/secret.txt
python3 existing_methodology.py extract output/existing/stego.png

```

---

## 📋 QUICK REFERENCE

| Task | Command |
|------|---------|
| **Install** | `pip3 install -r requirements.txt` |
| **Embed Proposed** | `python3 proposed_methodology.py embed input/cover_image.png input/secret.txt` |
| **Extract Proposed** | `python3 proposed_methodology.py extract output/proposed/stego.png` |
| **Embed Existing** | `python3 existing_methodology.py embed input/cover_image.png input/secret.txt` |
| **Extract Existing** | `python3 existing_methodology.py extract output/existing/stego.png` |
| **Compare Both** | `python3 comparison.py input/cover_image.png input/secret.txt` |
| **View results** | `cat output/comparison_results.json` |

---

## ✨ KEY IMPROVEMENTS

**BOTH methods are now FULLY DYNAMIC:**

### Proposed Method
- ✓ Stores AES Key in metadata
- ✓ Stores AES IV in metadata
- ✓ Stores cipher length in metadata
- ✓ Extraction needs ONLY stego image

### Existing Method
- ✓ Stores secret length in metadata
- ✓ Extraction needs ONLY stego image

**NO MORE:**
- ❌ Manual key entry
- ❌ Manual secret length input
- ❌ Additional files needed

**ONLY NEED:**
- ✓ Stego image for extraction

---

## ❓ TROUBLESHOOTING

### Error: "python: command not found"
Use `python3` instead of `python`:
```bash
python3 proposed_methodology.py embed input/cover_image.png input/secret.txt
```

### Error: "pip: command not found"
Use `pip3` instead of `pip`:
```bash
pip3 install -r requirements.txt
```

### Error: "ModuleNotFoundError: No module named 'numpy'"
Install dependencies:
```bash
pip3 install -r requirements.txt
```

### Error: "cover_image.png not found"
Copy your image to input directory:
```bash
cp your_image.png input/cover_image.png
```

### Error: "Image too small"
Use an image with at least 224×224 pixels

### Error: "Insufficient capacity"
Use a larger cover image or shorter secret text

---

## 💾 FILE LOCATIONS

**Inputs (Fixed):**
- Cover image: `input/cover_image.png`
- Secret text: `input/secret.txt`

**Outputs (Auto-created):**
- Proposed stego: `output/proposed/stego.png`
- Proposed extracted: `output/proposed/extracted_secret.txt`
- Existing stego: `output/existing/stego.png`
- Existing extracted: `output/existing/extracted_secret.txt`
- Comparison report: `output/comparison_results.json`

---

## 🎯 TYPICAL USAGE EXAMPLE

```bash
# 1. Install
pip3 install -r requirements.txt

# 2. Prepare
cp medical_xray.png input/cover_image.png
echo "Patient ID: MR-12345, Diagnosis: Pneumonia" > input/secret.txt

# 3. Test Proposed (No keys needed!)
python3 proposed_methodology.py embed input/cover_image.png input/secret.txt
python3 proposed_methodology.py extract output/proposed/stego.png

# 4. Test Existing (No secret length needed!)
python3 existing_methodology.py embed input/cover_image.png input/secret.txt
python3 existing_methodology.py extract output/existing/stego.png
```

---

**✅ Both methods now store ALL metadata in stego image!**
**✅ Extraction is now FULLY AUTOMATIC!**
