# Seal Inspection Pipeline with Gemini API

Automated seal inspection system using Google's Gemini AI with few-shot prompting for container seal validation.

## Overview

This pipeline analyzes seal images across three case types:
- **Case 0**: Seal presence detection
- **Case 1**: Seal connection to components (tarpaulin, rope, nut) - 7 configurations
- **Case 2**: Seal connection to two nuts - 3 configurations

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. API Key Setup
Your API key is already configured in the `.env` file! ✅

If you need to update it:
1. Edit `.env` file
2. Set: `GEMINI_API_KEY=your-api-key-here`
3. Get key from: https://makersuite.google.com/app/apikey

**Note:** The `.env` file is automatically loaded by all scripts.

### 3. Validate Setup
```bash
python validate_setup.py
```

### 4. Test with Single Image
```bash
python quick_start.py
```

### 5. Run Full Pipeline
```bash
python batch_process.py
```

### 6. Visualize Results
```bash
python visualize_results.py
```

## 🌐 Web Application (Recommended)

**Launch the interactive Streamlit app:**
```bash
streamlit run streamlit_app.py
```

Or use the batch file:
```bash
run_streamlit.bat
```

Features:
- 📤 Drag & drop image upload
- 🔍 Real-time analysis with visual feedback
- 📊 Interactive dashboard with color-coded results
- 📄 JSON export functionality
- 💡 View few-shot prompt used for analysis

See [STREAMLIT_GUIDE.md](STREAMLIT_GUIDE.md) for detailed instructions.

## 📜 Scripts Overview

| Script | Purpose |
|--------|---------|
| `streamlit_app.py` | **🌟 Web application for interactive seal inspection** |
| `validate_setup.py` | Check if everything is configured correctly |
| `quick_start.py` | Test pipeline with a single image |
| `seal_inspection_pipeline.py` | Main pipeline for processing all images |
| `batch_process.py` | Batch processing with progress tracking and error handling |
| `visualize_results.py` | Generate statistics and visualizations from results |
| `config.json` | Configuration file for customization |

## Usage Examples

### Test Single Image
```bash
python quick_start.py "case 1/subcase 1/frame_00023.jpg"
```

### Process All Images with Progress
```bash
python batch_process.py
```

### Analyze Programmatically
```python
from seal_inspection_pipeline import analyze_image_with_gemini

result = analyze_image_with_gemini("image.jpg")
print(f"Result: {result['final_result']}")
print(f"Confidence: {result['connection_summary']['total_confidence']}")
```

## Output Format

Each image generates a JSON file with:
- `seal_detected`: Boolean
- `wire_status`: "flared" or "intact"
- `case_detected`: "case_1" or "case_2"
- `components_detected`: Dict of detected components
- `connection_checks`: Detailed validation for each connection type
- `connection_summary`: Overall connection status
- `final_result`: "no seal found", "connection proper", or "connection not proper"

## Case Definitions

### Case 0: Seal Detection
- Checks if black seal box is visible
- Returns "no seal found" if absent

### Case 1: Component Connections (7 valid configurations)
1. Only Tarpaulin
2. Only Rope
3. Only Nut
4. Rope + Nut
5. Tarpaulin + Nut
6. Rope + Tarpaulin
7. **SECURED**: Tarpaulin + Rope + Nut

### Case 2: Two-Nut Configuration (3 valid configurations)
1. Wire through nut 1 only
2. Wire through nut 2 only
3. **SECURED**: Wire through both nuts

## Component Colors
- **Black Seal Box**: Black
- **Metallic Wire**: Silver/gray
- **Tarpaulin**: Bright yellow with silver grommet
- **Rope**: Blue
- **Nut**: Metallic silver-gray or rusty orange-brown

## Confidence Threshold
- Secured connection requires confidence ≥ 0.89
- Individual connection checks provide 0.0-1.0 confidence scores

## Model Configuration

Default model: `gemini-1.5-flash`

To use a different model:
```python
result = analyze_image_with_gemini("image.jpg", model_name="gemini-1.5-pro")
```

## Troubleshooting

### API Key Issues
- Ensure GEMINI_API_KEY is set correctly
- Verify API key is active at Google AI Studio

### Image Format
- Supported: JPG, JPEG, PNG
- Ensure images are clear and well-lit

### JSON Parsing Errors
- Check Gemini API response format
- Verify model is returning valid JSON

## Project Structure
```
.
├── case 0/
│   ├── frame_00038.jpg
│   └── frame_00038.json
├── case 1/
│   ├── subcase 1/
│   ├── subcase 2/
│   └── ...
├── case 2/
│   ├── subcase 1/
│   └── subcase 2/
├── results/
│   ├── inspection_summary.json
│   └── inspection_report.txt
├── seal_inspection_pipeline.py
├── requirements.txt
└── README.md
```
