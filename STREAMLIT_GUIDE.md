# Streamlit Web Application Guide

## Overview

The Streamlit app provides an interactive web interface for seal inspection. Upload any image and get instant analysis results with visual feedback.

## Features

- 📤 **Drag & Drop Upload**: Easy image upload interface
- 🔍 **Real-time Analysis**: Instant results using Gemini API
- 📊 **Visual Dashboard**: Color-coded status indicators
- 🔗 **Connection Details**: Detailed validation for each component
- 📄 **JSON Export**: Download results in JSON format
- 💡 **Prompt Viewer**: See the few-shot prompt used for analysis

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set API Key
```bash
# Windows CMD
set GEMINI_API_KEY=your-api-key-here

# Windows PowerShell
$env:GEMINI_API_KEY="your-api-key-here"
```

### 3. Launch App
```bash
streamlit run streamlit_app.py
```

Or use the batch file:
```bash
run_streamlit.bat
```

### 4. Open Browser
The app will automatically open at: `http://localhost:8501`

## Using the App

### Upload Image
1. Click "Browse files" or drag & drop an image
2. Supported formats: JPG, JPEG, PNG
3. Wait for analysis to complete (usually 2-5 seconds)

### View Results

#### Status Indicator
- 🟢 **Green**: Seal secured - connection proper
- 🔴 **Red**: Seal not secured - connection not proper
- 🟡 **Yellow**: No seal found

#### Metrics Dashboard
- **Wire Status**: Flared or Intact
- **Case Type**: Case 0, Case 1, or Case 2
- **Confidence**: Overall confidence score (0.0 - 1.0)

#### Component Detection
Visual indicators for:
- 🔲 Black Seal Box
- 🟨 Tarpaulin (Yellow)
- 🔵 Rope (Blue)
- ⚙️ Nut (Steel/Rusty)

#### Connection Summary
- **Connected**: List of successfully connected components
- **Missing**: List of components that should be connected but aren't

### Detailed Tabs

#### 📋 Connection Details
Shows validation for each connection type:
- Wire through tarpaulin
- Wire around rope
- Wire through nut
- Wire connects two nuts (Case 2)

Each includes:
- Pass/Fail status
- Confidence score
- Detailed reason

#### 📄 JSON Output
Complete JSON response with all analysis data. Includes download button to save results.

#### 💡 Few-Shot Prompt
View the complete prompt sent to Gemini API, including:
- Visual definitions
- Inspection logic
- 6 example scenarios

## Sidebar Options

### Model Selection
Choose between:
- **gemini-1.5-flash** (default): Faster, cost-effective
- **gemini-1.5-pro**: Higher accuracy, more detailed

### Display Options
- **Show Full JSON**: Toggle JSON display
- **Show Few-Shot Prompt**: Toggle prompt display

## Example Workflow

1. **Launch app**: `streamlit run streamlit_app.py`
2. **Upload test image**: Use images from `case 1/subcase 1/`
3. **Review results**: Check status, components, connections
4. **Download JSON**: Save results for records
5. **Upload another**: Test different cases

## Troubleshooting

### App Won't Start
```
Error: GEMINI_API_KEY not set
```
**Solution**: Set the environment variable before launching

### Analysis Fails
```
Error: Analysis failed
```
**Solutions**:
- Check internet connection
- Verify API key is valid
- Try different model (switch to gemini-1.5-pro)
- Check image format and quality

### Slow Performance
**Solutions**:
- Use gemini-1.5-flash model
- Ensure good internet connection
- Check API quota limits

### Port Already in Use
```
Error: Address already in use
```
**Solution**: Use different port
```bash
streamlit run streamlit_app.py --server.port 8502
```

## Advanced Configuration

### Custom Port
```bash
streamlit run streamlit_app.py --server.port 8080
```

### Custom Theme
Create `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

### Disable File Upload Limit
In `.streamlit/config.toml`:
```toml
[server]
maxUploadSize = 200
```

## API Usage & Costs

Each image analysis = 1 API call

**Gemini 1.5 Flash**:
- Free tier: 15 requests/minute
- Cost: Very low (check current pricing)

**Gemini 1.5 Pro**:
- Free tier: 2 requests/minute
- Cost: Higher than Flash

Monitor usage at: https://makersuite.google.com/

## Deployment

### Deploy to Streamlit Cloud

1. Push code to GitHub
2. Go to https://share.streamlit.io/
3. Connect repository
4. Add secret: `GEMINI_API_KEY`
5. Deploy!

### Deploy Locally (Production)

```bash
streamlit run streamlit_app.py --server.port 80 --server.address 0.0.0.0
```

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENV GEMINI_API_KEY=""

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py"]
```

Build and run:
```bash
docker build -t seal-inspection .
docker run -p 8501:8501 -e GEMINI_API_KEY=your-key seal-inspection
```

## Features Roadmap

Potential enhancements:
- [ ] Batch upload (multiple images)
- [ ] History/session management
- [ ] Comparison view (side-by-side)
- [ ] Export to PDF report
- [ ] Database integration
- [ ] User authentication
- [ ] Real-time camera capture
- [ ] Mobile-responsive design improvements

## Support

For issues or questions:
1. Check this guide
2. Review error messages in terminal
3. Verify API key and internet connection
4. Test with example images first

## Best Practices

1. **Test with examples first**: Use provided case images
2. **Check image quality**: Clear, well-lit images work best
3. **Review confidence scores**: Low scores may need manual verification
4. **Download results**: Keep JSON records for audit trail
5. **Monitor API usage**: Stay within quota limits

---

**Ready to start?**
```bash
streamlit run streamlit_app.py
```

Then upload an image and see the magic! ✨
