# Environment Setup with .env File

## ✅ Your Setup

Your API key is now configured in the `.env` file, which is automatically loaded by all scripts.

## 📁 .env File

Your `.env` file contains:
```
GEMINI_API_KEY=AIzaSyDP9n0wDcJwWpmhutIQCayBLMoMI96axa8
```

**Important:** 
- ⚠️ Never commit `.env` to version control
- ✅ Add `.env` to your `.gitignore` file

## 🚀 Quick Start (No Manual API Key Setup Needed!)

Since the API key is in `.env`, you can directly run:

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Validate Setup
```bash
python validate_setup.py
```

### 3. Launch Streamlit App
```bash
streamlit run streamlit_app.py
```

Or use the batch file:
```bash
run_streamlit.bat
```

## 🔧 Model Configuration

The system is now configured to use **Gemini 1.5 Flash 8B** by default:
- Fastest response time
- Most cost-effective
- Optimized for efficiency (similar to "Nano" concept)

### Available Models

| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| `gemini-1.5-flash-8b` | ⚡⚡⚡ Fastest | 💰 Lowest | Quick analysis, high volume |
| `gemini-1.5-flash` | ⚡⚡ Fast | 💰💰 Low | Balanced performance |
| `gemini-1.5-pro` | ⚡ Slower | 💰💰💰 Higher | Maximum accuracy |

### Change Model

**In Streamlit App:**
- Use the dropdown in the sidebar

**In Code:**
```python
from seal_inspection_pipeline import analyze_image_with_gemini

# Use Flash 8B (default - fastest)
result = analyze_image_with_gemini("image.jpg")

# Use Flash
result = analyze_image_with_gemini("image.jpg", model_name="gemini-1.5-flash")

# Use Pro
result = analyze_image_with_gemini("image.jpg", model_name="gemini-1.5-pro")
```

**In config.json:**
```json
{
  "model_name": "gemini-1.5-flash-8b"
}
```

## 🔒 Security Best Practices

### 1. Create .gitignore
```bash
echo .env >> .gitignore
echo __pycache__/ >> .gitignore
echo *.pyc >> .gitignore
echo results/ >> .gitignore
echo temp_upload.jpg >> .gitignore
```

### 2. Never Share .env File
- Don't commit to Git
- Don't share in screenshots
- Don't paste in public forums

### 3. Rotate API Keys Regularly
- Generate new key at: https://makersuite.google.com/app/apikey
- Update `.env` file
- Delete old key from Google Console

## 📝 .env File Template

If you need to recreate the `.env` file:

```bash
# .env
GEMINI_API_KEY=your-api-key-here
```

## 🧪 Test Your Setup

```bash
# 1. Validate everything is working
python validate_setup.py

# 2. Test with single image
python quick_start.py

# 3. Launch web app
streamlit run streamlit_app.py
```

## ✅ What Changed

All scripts now automatically:
1. Load `.env` file using `python-dotenv`
2. Read `GEMINI_API_KEY` from environment
3. Use `gemini-1.5-flash-8b` as default model

**No manual environment variable setup needed!** 🎉

## 🆘 Troubleshooting

### Issue: API Key Not Found
```
Error: GEMINI_API_KEY not set
```

**Solution:**
1. Check `.env` file exists in project root
2. Verify it contains: `GEMINI_API_KEY=your-key`
3. No spaces around `=`
4. No quotes around the key

### Issue: Module Not Found
```
ModuleNotFoundError: No module named 'dotenv'
```

**Solution:**
```bash
pip install python-dotenv
```

Or reinstall all:
```bash
pip install -r requirements.txt
```

### Issue: Invalid API Key
```
Error 400: API key not valid
```

**Solution:**
1. Verify key is correct in `.env`
2. Generate new key at: https://makersuite.google.com/app/apikey
3. Update `.env` with new key

## 🎯 Ready to Go!

Your setup is complete. Just run:

```bash
streamlit run streamlit_app.py
```

Upload an image and start inspecting! 🔒✨
