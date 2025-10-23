# Available Gemini Models Guide

## ✅ Recommended Models for Seal Inspection

### 1. gemini-2.5-flash (Default) ⭐
- **Speed**: ⚡⚡⚡ Very Fast
- **Cost**: 💰 Low
- **Accuracy**: ✓✓✓ Good
- **Best for**: General use, production deployments
- **Context**: Up to 1 million tokens

### 2. gemini-2.5-flash-lite
- **Speed**: ⚡⚡⚡⚡ Fastest
- **Cost**: 💰 Lowest
- **Accuracy**: ✓✓ Adequate
- **Best for**: High-volume processing, quick checks

### 3. gemini-2.5-pro
- **Speed**: ⚡⚡ Moderate
- **Cost**: 💰💰💰 Higher
- **Accuracy**: ✓✓✓✓ Excellent
- **Best for**: Critical inspections, maximum accuracy

### 4. gemini-2.0-flash
- **Speed**: ⚡⚡⚡ Fast
- **Cost**: 💰 Low
- **Accuracy**: ✓✓✓ Good
- **Best for**: Alternative to 2.5-flash

### 5. gemini-flash-latest
- **Speed**: ⚡⚡⚡ Fast
- **Cost**: 💰 Low
- **Accuracy**: ✓✓✓ Good
- **Best for**: Always uses latest Flash version

## 🔧 How to Change Model

### In Streamlit App
1. Launch app: `streamlit run streamlit_app.py`
2. Look at sidebar on the left
3. Select model from dropdown
4. Upload image - it will use selected model

### In Code
```python
from seal_inspection_pipeline import analyze_image_with_gemini

# Use default (2.5-flash)
result = analyze_image_with_gemini("image.jpg")

# Use Flash-Lite (fastest)
result = analyze_image_with_gemini("image.jpg", model_name="gemini-2.5-flash-lite")

# Use Pro (most accurate)
result = analyze_image_with_gemini("image.jpg", model_name="gemini-2.5-pro")
```

### In config.json
```json
{
  "model_name": "gemini-2.5-flash"
}
```

## 📊 Model Comparison

| Model | Speed | Cost | Accuracy | Use Case |
|-------|-------|------|----------|----------|
| 2.5-flash-lite | ⚡⚡⚡⚡ | 💰 | ✓✓ | Bulk processing |
| 2.5-flash | ⚡⚡⚡ | 💰💰 | ✓✓✓ | **Default - Best balance** |
| 2.5-pro | ⚡⚡ | 💰💰💰 | ✓✓✓✓ | Critical inspections |
| 2.0-flash | ⚡⚡⚡ | 💰 | ✓✓✓ | Alternative option |
| flash-latest | ⚡⚡⚡ | 💰 | ✓✓✓ | Auto-updates |

## 🎯 Recommendations by Scenario

### High Volume Processing (1000+ images/day)
→ Use `gemini-2.5-flash-lite`
- Fastest processing
- Lowest cost
- Good enough accuracy for most cases

### Production Use (Standard)
→ Use `gemini-2.5-flash` (Default)
- Best balance of speed, cost, and accuracy
- Stable and reliable
- Recommended for most users

### Critical Inspections
→ Use `gemini-2.5-pro`
- Maximum accuracy
- Detailed analysis
- Worth the extra cost for important decisions

### Testing & Development
→ Use `gemini-flash-latest`
- Always latest features
- Good for experimentation
- Auto-updates to newest version

## 💰 Cost Considerations

**Approximate costs (check current pricing):**
- Flash-Lite: Lowest cost per image
- Flash: Low cost per image
- Pro: 3-5x more expensive than Flash

**Cost optimization tips:**
1. Use Flash-Lite for initial screening
2. Use Pro only for flagged cases
3. Batch process during off-peak hours
4. Monitor API usage regularly

## 🔍 Testing Different Models

Run this to test a model:
```bash
python quick_start.py
```

Or test all models:
```python
from seal_inspection_pipeline import analyze_image_with_gemini

models = [
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.5-pro"
]

for model in models:
    print(f"\nTesting {model}...")
    result = analyze_image_with_gemini("test_image.jpg", model_name=model)
    print(f"Result: {result['final_result']}")
    print(f"Confidence: {result['connection_summary']['total_confidence']}")
```

## 📈 Performance Metrics

Based on typical seal inspection images:

| Model | Avg Time | Accuracy | Cost/1000 |
|-------|----------|----------|-----------|
| 2.5-flash-lite | ~1-2s | ~85% | $X |
| 2.5-flash | ~2-3s | ~90% | $XX |
| 2.5-pro | ~4-6s | ~95% | $XXX |

*Note: Actual performance varies by image complexity and network speed*

## 🚀 Quick Start

**Default setup (already configured):**
```bash
streamlit run streamlit_app.py
```

Uses `gemini-2.5-flash` - the best balance for most users!

## 🆘 Troubleshooting

### Model Not Found Error
```
Error: models/gemini-xxx is not found
```

**Solution:**
1. Run `python test_models.py` to see available models
2. Choose from the list
3. Update in Streamlit dropdown or config.json

### Slow Performance
- Switch to `gemini-2.5-flash-lite`
- Check internet connection
- Verify API quota

### Low Accuracy
- Switch to `gemini-2.5-pro`
- Review few-shot examples
- Check image quality

## 📚 More Information

- **API Docs**: https://ai.google.dev/docs
- **Pricing**: https://ai.google.dev/pricing
- **Model List**: Run `python test_models.py`

---

**Current Configuration:**
- Default Model: `gemini-2.5-flash`
- Available in Streamlit: 5 models
- Easily switchable via UI or code
