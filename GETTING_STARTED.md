# 🚀 Getting Started Checklist

Follow these steps to get your seal inspection system up and running!

## ✅ Pre-requisites

- [ ] Python 3.9 or higher installed
- [ ] Internet connection (for API calls)
- [ ] Google account (for Gemini API key)

## 📋 Setup Steps

### Step 1: Get Gemini API Key
- [ ] Visit https://makersuite.google.com/app/apikey
- [ ] Sign in with Google account
- [ ] Click "Create API Key"
- [ ] Copy the API key (keep it secure!)

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

- [ ] Run the command above
- [ ] Wait for installation to complete
- [ ] Verify no errors occurred

### Step 3: Set API Key

**Windows CMD:**
```bash
set GEMINI_API_KEY=your-api-key-here
```

**Windows PowerShell:**
```bash
$env:GEMINI_API_KEY="your-api-key-here"
```

- [ ] Replace `your-api-key-here` with your actual key
- [ ] Run the command in your terminal
- [ ] Keep terminal open (key is session-specific)

### Step 4: Validate Setup
```bash
python validate_setup.py
```

Expected output:
```
✓ GEMINI_API_KEY is set
✓ google.generativeai is installed
✓ PIL is installed
✓ tqdm is installed
✓ case 0 exists (X images)
✓ case 1 exists (X images)
✓ case 2 exists (X images)
✓ config.json exists
✓ ALL CHECKS PASSED - Ready to run!
```

- [ ] All checks show ✓ (green checkmarks)
- [ ] No ✗ (red X marks) appear

## 🎯 Choose Your Path

### Option A: Web Application (Recommended for Beginners)

**Launch the interactive web app:**
```bash
streamlit run streamlit_app.py
```

Or double-click:
```bash
run_streamlit.bat
```

- [ ] App opens in browser at http://localhost:8501
- [ ] You see "Seal Inspection System" header
- [ ] Upload button is visible

**Test it:**
1. [ ] Click "Browse files" or drag & drop an image
2. [ ] Upload a test image from `case 1/subcase 1/`
3. [ ] Wait 2-5 seconds for analysis
4. [ ] See results with color-coded status
5. [ ] Download JSON if needed

✅ **Success!** You're ready to inspect seals via web interface!

### Option B: Command Line (For Batch Processing)

**Test single image:**
```bash
python quick_start.py
```

- [ ] Script runs without errors
- [ ] JSON result is displayed
- [ ] Result file is created

**Process all images:**
```bash
python batch_process.py
```

- [ ] Progress bar appears
- [ ] Images are processed one by one
- [ ] Summary is saved to `results/` folder

**View statistics:**
```bash
python visualize_results.py
```

- [ ] Statistics are displayed
- [ ] CSV file is created
- [ ] Report is generated

✅ **Success!** You're ready for batch processing!

### Option C: Python Integration (For Developers)

**Test in Python:**
```python
from seal_inspection_pipeline import analyze_image_with_gemini

# Analyze an image
result = analyze_image_with_gemini("case 1/subcase 1/frame_00023.jpg")

# Print result
print(result['final_result'])
print(result['connection_summary']['total_confidence'])
```

- [ ] Import works without errors
- [ ] Function returns result dictionary
- [ ] JSON structure is correct

✅ **Success!** You're ready to integrate into your code!

## 🧪 Test Cases

### Test 1: No Seal Found (Case 0)
```bash
python quick_start.py "case 0/frame_00038.jpg"
```

Expected:
- [ ] `"seal_detected": false`
- [ ] `"final_result": "no seal found"`

### Test 2: Partial Connection (Case 1)
```bash
python quick_start.py "case 1/subcase 1/frame_00023.jpg"
```

Expected:
- [ ] `"seal_detected": true`
- [ ] `"case_detected": "case_1"`
- [ ] Some connections detected, some missing
- [ ] `"final_result": "connection not proper"` (if not all connected)

### Test 3: Full Connection (Case 1 Subcase 7)
```bash
python quick_start.py "case 1/subcase 7/frame_00003.jpg"
```

Expected:
- [ ] `"seal_detected": true`
- [ ] `"case_detected": "case_1"`
- [ ] All connections detected
- [ ] `"final_result": "connection proper"`
- [ ] `"connection_status": "secured"`

### Test 4: Two Nuts (Case 2)
```bash
python quick_start.py "case 2/subcase 1/frame_00012.jpg"
```

Expected:
- [ ] `"seal_detected": true`
- [ ] `"case_detected": "case_2"`
- [ ] Wire connection to nuts checked

## 🎓 Learning Path

### Beginner
1. [ ] Read README.md
2. [ ] Complete setup steps above
3. [ ] Use web app to test images
4. [ ] Review JSON outputs
5. [ ] Understand case types

### Intermediate
1. [ ] Read USAGE_GUIDE.md
2. [ ] Run batch processing
3. [ ] Analyze statistics
4. [ ] Customize config.json
5. [ ] Export results to CSV

### Advanced
1. [ ] Read PROJECT_SUMMARY.md
2. [ ] Integrate into Python code
3. [ ] Modify few-shot prompt
4. [ ] Add custom examples
5. [ ] Deploy to production

## 🐛 Troubleshooting

### Issue: API Key Error
```
Error: GEMINI_API_KEY not set
```
**Solution:**
- [ ] Set environment variable again
- [ ] Make sure no typos in key
- [ ] Use same terminal window

### Issue: Import Error
```
ModuleNotFoundError: No module named 'streamlit'
```
**Solution:**
- [ ] Run `pip install -r requirements.txt` again
- [ ] Check Python version (3.9+)
- [ ] Try `pip install streamlit` separately

### Issue: Analysis Fails
```
Error: Analysis failed
```
**Solution:**
- [ ] Check internet connection
- [ ] Verify API key is valid
- [ ] Try different model (gemini-1.5-pro)
- [ ] Check image file is not corrupted

### Issue: Slow Performance
**Solution:**
- [ ] Use gemini-1.5-flash (faster)
- [ ] Check internet speed
- [ ] Verify API quota not exceeded

## 📚 Documentation Quick Links

- **Quick Start**: [README.md](README.md)
- **Web App Guide**: [STREAMLIT_GUIDE.md](STREAMLIT_GUIDE.md)
- **Detailed Usage**: [USAGE_GUIDE.md](USAGE_GUIDE.md)
- **Project Overview**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## ✨ You're All Set!

Once all checkboxes above are complete, you have:
- ✅ Working API connection
- ✅ All dependencies installed
- ✅ Validated setup
- ✅ Tested with sample images
- ✅ Understanding of case types

## 🎯 Next Steps

Choose what you want to do:

### For Quick Inspection
```bash
streamlit run streamlit_app.py
```
Upload images and get instant results!

### For Batch Processing
```bash
python batch_process.py
```
Process all images at once!

### For Integration
```python
from seal_inspection_pipeline import analyze_image_with_gemini
result = analyze_image_with_gemini("your_image.jpg")
```
Use in your own code!

---

## 🆘 Need Help?

1. Check error message carefully
2. Review troubleshooting section above
3. Verify all setup steps completed
4. Test with provided example images first
5. Check API key and internet connection

---

## 🎉 Success Indicators

You know it's working when:
- ✅ No error messages appear
- ✅ Results display correctly
- ✅ JSON structure is valid
- ✅ Confidence scores are 0.0-1.0
- ✅ Status matches visual inspection

**Happy Inspecting! 🔒✨**
