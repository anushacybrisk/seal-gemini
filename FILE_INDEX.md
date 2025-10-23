# 📁 Complete File Index

Quick reference guide to all files in the seal inspection pipeline.

## 🌐 Web Application Files

### `streamlit_app.py`
**Interactive web interface for seal inspection**
- Upload images via drag & drop
- Real-time analysis with visual feedback
- Color-coded status indicators
- JSON export functionality
- View few-shot prompt

**Usage:**
```bash
streamlit run streamlit_app.py
```

### `run_streamlit.bat`
**Windows batch file to launch Streamlit app**
- Quick launcher for Windows users
- Checks for API key reminder

**Usage:**
```bash
run_streamlit.bat
```

## 🔧 Core Pipeline Files

### `seal_inspection_pipeline.py`
**Main analysis engine with few-shot prompting**
- Creates comprehensive few-shot prompt with 6 examples
- Handles Gemini API communication
- Processes images and returns JSON results
- Includes all case logic (0, 1, 2)

**Key Functions:**
- `create_few_shot_prompt()` - Builds the prompt
- `analyze_image_with_gemini(image_path, model_name)` - Analyzes single image
- `process_directory(directory_path)` - Processes all images in directory

**Usage:**
```python
from seal_inspection_pipeline import analyze_image_with_gemini
result = analyze_image_with_gemini("image.jpg")
```

### `batch_process.py`
**Batch processing with progress tracking**
- Processes multiple images with progress bar
- Error handling and retry logic
- Generates summary and detailed reports
- Configurable via config.json

**Key Functions:**
- `batch_process_with_progress()` - Main batch processor
- `generate_detailed_report()` - Creates text report
- `collect_all_images()` - Finds all images in directory

**Usage:**
```bash
python batch_process.py
```

### `quick_start.py`
**Single image testing tool**
- Quick way to test pipeline
- Tests with default images or custom path
- Saves result as JSON

**Usage:**
```bash
python quick_start.py "path/to/image.jpg"
```

### `validate_setup.py`
**Setup validation script**
- Checks API key configuration
- Verifies dependencies installed
- Validates directory structure
- Confirms config file exists

**Usage:**
```bash
python validate_setup.py
```

## 📊 Analysis & Reporting Files

### `visualize_results.py`
**Statistics and visualization generator**
- Loads results from summary JSON
- Prints comprehensive statistics
- Lists problematic cases
- Exports to CSV

**Key Functions:**
- `print_statistics(results)` - Display stats
- `list_problematic_cases(results)` - Find issues
- `export_summary_csv(results)` - Export to CSV

**Usage:**
```bash
python visualize_results.py
```

### `config.json`
**Configuration file**
```json
{
  "model_name": "gemini-1.5-flash",
  "confidence_threshold": 0.89,
  "output_directory": "results",
  "retry_on_failure": true,
  "max_retries": 3
}
```

**Customizable Settings:**
- Model selection (flash/pro)
- Confidence threshold
- Output directory
- Retry behavior
- File formats

## 📚 Documentation Files

### `README.md`
**Quick start guide**
- Overview of the project
- Quick setup instructions
- Basic usage examples
- Scripts overview table

**For:** First-time users, quick reference

### `GETTING_STARTED.md`
**Step-by-step setup checklist**
- Pre-requisites
- Detailed setup steps
- Test cases
- Troubleshooting
- Success indicators

**For:** New users, setup validation

### `USAGE_GUIDE.md`
**Comprehensive usage documentation**
- Pipeline architecture
- Few-shot prompting strategy
- API integration details
- Advanced usage examples
- Best practices

**For:** Intermediate users, detailed reference

### `STREAMLIT_GUIDE.md`
**Web application guide**
- App features overview
- Usage instructions
- Sidebar options
- Deployment guide
- Troubleshooting

**For:** Web app users

### `PROJECT_SUMMARY.md`
**Complete project overview**
- Project structure
- Key features
- Technology stack
- Workflow examples
- Performance metrics

**For:** Developers, project overview

### `FILE_INDEX.md`
**This file - complete file reference**
- Description of every file
- Usage examples
- Quick reference

**For:** Navigation, quick lookup

## 📦 Dependency Files

### `requirements.txt`
**Python package dependencies**
```
google-generativeai>=0.3.0
Pillow>=10.0.0
tqdm>=4.65.0
streamlit>=1.28.0
```

**Installation:**
```bash
pip install -r requirements.txt
```

## 📂 Data Structure (Your Existing Files)

### `case 0/`
**Seal detection test cases**
- Images where seal may or may not be present
- JSON files with expected outputs
- Used in few-shot examples

**Example:**
- `frame_00038.jpg` + `frame_00038.json`

### `case 1/`
**Component connection test cases**
- 7 subcases for different connection patterns
- Images with tarpaulin, rope, and/or nut
- JSON files with connection validation

**Subcases:**
1. Only Tarpaulin
2. Only Rope
3. Only Nut
4. Rope + Nut
5. Tarpaulin + Nut
6. Rope + Tarpaulin
7. All three (SECURED)

**Example:**
- `case 1/subcase 1/frame_00023.jpg` + `frame_00023.json`

### `case 2/`
**Two-nut configuration test cases**
- Images with two nuts
- Wire connection validation
- JSON files with nut connection status

**Subcases:**
1. Wire through nut 1 only
2. Wire through nut 2 only
3. Wire through both nuts (SECURED)

**Example:**
- `case 2/subcase 1/frame_00012.jpg` + `frame_00012.json`

## 📁 Generated Output Files

### `results/`
**Output directory (created automatically)**

#### `inspection_summary.json`
Complete results for all processed images
```json
{
  "total_processed": 100,
  "total_failed": 2,
  "results": { ... },
  "failed": [ ... ]
}
```

#### `detailed_report.txt`
Human-readable text report with:
- Overall statistics
- Case-wise breakdown
- Wire status distribution
- Detailed results per image

#### `summary.csv`
CSV export with columns:
- Image Path
- Seal Detected
- Case
- Wire Status
- Final Result
- Confidence
- Connections Detected/Missing

#### `inspection_report.txt`
Alternative text report format

## 🔄 Workflow Files

### Typical File Flow

```
1. INPUT
   ├── Your image (uploaded or in case directories)
   └── config.json (settings)

2. PROCESSING
   ├── seal_inspection_pipeline.py (analysis)
   ├── Few-shot prompt (from existing JSON examples)
   └── Gemini API (AI processing)

3. OUTPUT
   ├── Individual JSON result
   ├── results/inspection_summary.json
   ├── results/detailed_report.txt
   └── results/summary.csv
```

## 🎯 Quick File Lookup

### "I want to..."

**...upload and analyze one image quickly**
→ Use `streamlit_app.py` or `quick_start.py`

**...process all images at once**
→ Use `batch_process.py`

**...see statistics from previous run**
→ Use `visualize_results.py`

**...check if setup is correct**
→ Use `validate_setup.py`

**...understand the system**
→ Read `PROJECT_SUMMARY.md`

**...get started from scratch**
→ Follow `GETTING_STARTED.md`

**...integrate into my code**
→ Import from `seal_inspection_pipeline.py`

**...change settings**
→ Edit `config.json`

**...deploy web app**
→ Read `STREAMLIT_GUIDE.md`

**...understand few-shot prompting**
→ Read `USAGE_GUIDE.md`

## 📊 File Dependencies

```
streamlit_app.py
└── seal_inspection_pipeline.py
    └── google.generativeai
    └── PIL

batch_process.py
└── seal_inspection_pipeline.py
└── config.json
└── tqdm

visualize_results.py
└── results/inspection_summary.json

validate_setup.py
└── config.json
└── case directories
```

## 🔧 Maintenance Files

### Files to Modify for Customization

**Change AI model or settings:**
→ Edit `config.json`

**Update few-shot examples:**
→ Edit `seal_inspection_pipeline.py` (create_few_shot_prompt function)

**Customize web interface:**
→ Edit `streamlit_app.py`

**Add new case types:**
→ Edit `seal_inspection_pipeline.py` (prompt and logic)

**Change output format:**
→ Edit `batch_process.py` or `visualize_results.py`

### Files NOT to Modify (Unless Necessary)

- `requirements.txt` (unless adding dependencies)
- `validate_setup.py` (core validation logic)
- Existing JSON files in case directories (training examples)

## 📝 File Size Reference

| File | Approximate Size | Type |
|------|-----------------|------|
| `streamlit_app.py` | ~10 KB | Python |
| `seal_inspection_pipeline.py` | ~15 KB | Python |
| `batch_process.py` | ~8 KB | Python |
| `visualize_results.py` | ~7 KB | Python |
| `USAGE_GUIDE.md` | ~12 KB | Markdown |
| `PROJECT_SUMMARY.md` | ~10 KB | Markdown |
| Images (JPG) | ~50-200 KB each | Image |
| JSON results | ~1-2 KB each | JSON |

## 🎓 Learning Path by File

### Beginner Path
1. `GETTING_STARTED.md` - Setup
2. `README.md` - Overview
3. `streamlit_app.py` - Use web interface
4. `STREAMLIT_GUIDE.md` - Learn web app

### Intermediate Path
1. `quick_start.py` - Test single images
2. `batch_process.py` - Process multiple
3. `visualize_results.py` - Analyze results
4. `USAGE_GUIDE.md` - Deep dive

### Advanced Path
1. `seal_inspection_pipeline.py` - Core logic
2. `config.json` - Customization
3. `PROJECT_SUMMARY.md` - Architecture
4. Modify and extend

---

## 🔍 Quick Search

**Find by purpose:**
- Analysis: `seal_inspection_pipeline.py`, `batch_process.py`
- Interface: `streamlit_app.py`
- Validation: `validate_setup.py`, `quick_start.py`
- Reporting: `visualize_results.py`
- Documentation: All `.md` files
- Configuration: `config.json`

**Find by user type:**
- End User: `streamlit_app.py`, `STREAMLIT_GUIDE.md`
- Developer: `seal_inspection_pipeline.py`, `USAGE_GUIDE.md`
- Administrator: `config.json`, `batch_process.py`
- New User: `GETTING_STARTED.md`, `README.md`

---

**Need help finding something? Check this index first!** 📚
