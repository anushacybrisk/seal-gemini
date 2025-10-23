# Seal Inspection Pipeline - Complete Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Pipeline Architecture](#pipeline-architecture)
3. [Few-Shot Prompting Strategy](#few-shot-prompting-strategy)
4. [API Integration](#api-integration)
5. [Advanced Usage](#advanced-usage)
6. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Step 1: Validate Setup
```bash
python validate_setup.py
```

This checks:
- Gemini API key configuration
- Required dependencies
- Directory structure
- Configuration files

### Step 2: Test with Single Image
```bash
python quick_start.py
```

Or specify an image:
```bash
python quick_start.py "case 1/subcase 1/frame_00023.jpg"
```

### Step 3: Run Full Pipeline
```bash
# Process all images
python seal_inspection_pipeline.py

# Or use batch processing with progress tracking
python batch_process.py
```

---

## Pipeline Architecture

### Component Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    INPUT: Image Files                        │
│              (case 0, case 1, case 2 directories)           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Few-Shot Prompt Construction                    │
│  - Visual definitions (colors, shapes)                       │
│  - Case logic (0, 1, 2)                                     │
│  - 6 example scenarios with expected outputs                │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                 Gemini API Processing                        │
│  - Image encoding                                            │
│  - Vision-language model analysis                            │
│  - JSON response generation                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Result Processing & Validation                  │
│  - JSON parsing                                              │
│  - Confidence scoring                                        │
│  - Connection validation                                     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   OUTPUT Generation                          │
│  - Individual JSON files per image                           │
│  - Summary report (JSON)                                     │
│  - Detailed text report                                      │
│  - Statistics and analytics                                  │
└─────────────────────────────────────────────────────────────┘
```

### File Structure

```
seal-inspection/
├── seal_inspection_pipeline.py    # Main pipeline
├── batch_process.py                # Batch processing with progress
├── quick_start.py                  # Single image testing
├── validate_setup.py               # Setup validation
├── config.json                     # Configuration
├── requirements.txt                # Dependencies
├── README.md                       # Quick reference
├── USAGE_GUIDE.md                  # This file
│
├── case 0/                         # Seal detection cases
│   ├── frame_*.jpg
│   └── frame_*.json
│
├── case 1/                         # Component connection cases
│   ├── subcase 1/
│   ├── subcase 2/
│   └── ...
│
├── case 2/                         # Two-nut cases
│   ├── subcase 1/
│   └── subcase 2/
│
└── results/                        # Generated outputs
    ├── inspection_summary.json
    └── detailed_report.txt
```

---

## Few-Shot Prompting Strategy

### Why Few-Shot Prompting?

Few-shot prompting provides the model with concrete examples of:
1. **Input-output mapping**: What to expect and how to respond
2. **Format consistency**: Exact JSON structure required
3. **Edge cases**: Different scenarios (no seal, partial connections, full connections)
4. **Confidence calibration**: How to assign confidence scores

### Prompt Structure

The prompt includes:

#### 1. Visual Definitions
```
- Black Seal Box: Black, at wire end
- Metallic Wire: Silver/gray, can be "flared" or "intact"
- Tarpaulin: Bright yellow with silver grommet
- Rope: Blue nylon/braided
- Nut: Silver-gray or rusty orange-brown, hexagonal
```

#### 2. Inspection Logic
```
STEP 1: Detect Seal (Case 0)
STEP 2: Identify Components & Case Type
STEP 3: Connection Validation
STEP 4: Final Result
```

#### 3. Six Example Scenarios

**Example 1**: Case 0 - No seal found
**Example 2**: Case 1 - Only tarpaulin connected (not secured)
**Example 3**: Case 1 - Only rope connected (not secured)
**Example 4**: Case 1 - All components connected (SECURED)
**Example 5**: Case 2 - One nut connected (not secured)
**Example 6**: Case 2 - Both nuts connected (SECURED)

Each example includes:
- Image description
- Complete JSON output
- Confidence scores
- Detailed reasons

### Confidence Scoring Guidelines

The model learns from examples to assign:
- **0.90-1.0**: Clear, unambiguous connection
- **0.70-0.89**: Likely connection, minor occlusion
- **0.50-0.69**: Uncertain, significant occlusion
- **0.0-0.49**: No connection or fail

Threshold for "secured" status: **0.89**

---

## API Integration

### Gemini API Setup

1. **Get API Key**
   - Visit: https://makersuite.google.com/app/apikey
   - Create new API key
   - Copy the key

2. **Set Environment Variable**
   ```bash
   # Windows CMD
   set GEMINI_API_KEY=your-api-key-here
   
   # Windows PowerShell
   $env:GEMINI_API_KEY="your-api-key-here"
   ```

3. **Verify**
   ```bash
   python validate_setup.py
   ```

### Model Selection

Available models:
- `gemini-1.5-flash` (default) - Fast, cost-effective
- `gemini-1.5-pro` - Higher accuracy, slower

Change in `config.json`:
```json
{
  "model_name": "gemini-1.5-pro"
}
```

Or programmatically:
```python
result = analyze_image_with_gemini(
    "image.jpg", 
    model_name="gemini-1.5-pro"
)
```

### API Response Handling

The pipeline handles:
- Markdown code block removal (```json ... ```)
- JSON parsing errors
- Retry logic (configurable)
- Rate limiting (with delays)

---

## Advanced Usage

### Custom Configuration

Edit `config.json`:

```json
{
  "model_name": "gemini-1.5-flash",
  "confidence_threshold": 0.89,
  "output_directory": "results",
  "retry_on_failure": true,
  "max_retries": 3,
  "save_individual_results": true
}
```

### Process Specific Cases

```python
from seal_inspection_pipeline import process_directory

# Process only Case 1
results = process_directory("case 1")

# Process specific subcase
results = process_directory("case 1/subcase 3")
```

### Custom Analysis

```python
from seal_inspection_pipeline import analyze_image_with_gemini
import json

# Analyze single image
result = analyze_image_with_gemini("path/to/image.jpg")

# Check if secured
if result.get('final_result') == 'connection proper':
    print("✓ SECURED")
else:
    print("✗ NOT SECURED")

# Get confidence
confidence = result.get('connection_summary', {}).get('total_confidence', 0)
print(f"Confidence: {confidence:.2f}")

# Get missing connections
missing = result.get('connection_summary', {}).get('connections_missing', [])
print(f"Missing: {', '.join(missing)}")
```

### Batch Processing with Custom Logic

```python
from batch_process import batch_process_with_progress, load_config

# Run with custom config
config = load_config("custom_config.json")
results, failed = batch_process_with_progress("custom_config.json")

# Filter results
secured = {k: v for k, v in results.items() 
           if v.get('final_result') == 'connection proper'}

print(f"Secured seals: {len(secured)}/{len(results)}")
```

### Export to CSV

```python
import csv
import json

# Load results
with open('results/inspection_summary.json', 'r') as f:
    data = json.load(f)

# Export to CSV
with open('results/inspection_results.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Image', 'Seal Detected', 'Case', 'Wire Status', 
                     'Final Result', 'Confidence'])
    
    for img, result in data['results'].items():
        writer.writerow([
            img,
            result.get('seal_detected', ''),
            result.get('case_detected', ''),
            result.get('wire_status', ''),
            result.get('final_result', ''),
            result.get('connection_summary', {}).get('total_confidence', '')
        ])
```

---

## Troubleshooting

### Common Issues

#### 1. API Key Not Set
```
Error: GEMINI_API_KEY environment variable not set
```
**Solution**: Set the environment variable as shown in setup

#### 2. Import Error
```
ModuleNotFoundError: No module named 'google.generativeai'
```
**Solution**: 
```bash
pip install -r requirements.txt
```

#### 3. JSON Parsing Error
```
JSONDecodeError: Expecting value
```
**Solution**: 
- Check if model is returning valid JSON
- Try with `gemini-1.5-pro` for better JSON compliance
- Check API response in error logs

#### 4. Rate Limiting
```
Error 429: Resource exhausted
```
**Solution**:
- Add delays between requests
- Reduce batch size
- Upgrade API quota

#### 5. Image Format Issues
```
Error: Cannot identify image file
```
**Solution**:
- Ensure image is JPG, JPEG, or PNG
- Check file is not corrupted
- Verify file path is correct

### Debug Mode

Enable detailed logging:

```python
import logging

logging.basicConfig(level=logging.DEBUG)

# Run pipeline
from seal_inspection_pipeline import analyze_image_with_gemini
result = analyze_image_with_gemini("image.jpg")
```

### Performance Optimization

1. **Use Flash Model**: Faster, cheaper
2. **Batch Processing**: Use `batch_process.py` with progress tracking
3. **Parallel Processing**: Modify to use threading (advanced)
4. **Cache Results**: Skip already processed images

---

## Best Practices

1. **Always validate setup first**: Run `validate_setup.py`
2. **Test with single image**: Use `quick_start.py` before full pipeline
3. **Monitor confidence scores**: Low confidence may need manual review
4. **Review failed images**: Check `failed` list in summary
5. **Backup original JSONs**: Before reprocessing
6. **Use version control**: Track prompt changes and results

---

## Support & Resources

- **Gemini API Docs**: https://ai.google.dev/docs
- **Model Pricing**: https://ai.google.dev/pricing
- **API Key Management**: https://makersuite.google.com/app/apikey

---

## Next Steps

1. Run validation: `python validate_setup.py`
2. Test single image: `python quick_start.py`
3. Process all images: `python batch_process.py`
4. Review results in `results/` directory
5. Customize prompt or config as needed
