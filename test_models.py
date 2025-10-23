"""
Test script to list available Gemini models
"""
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

print("Available Gemini Models:")
print("=" * 80)

try:
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
            print(f"  Display Name: {model.display_name}")
            print(f"  Description: {model.description}")
            print()
except Exception as e:
    print(f"Error listing models: {e}")

print("=" * 80)
print("\nRecommended models for this project:")
print("  - gemini-1.5-flash (fast, cost-effective)")
print("  - gemini-1.5-pro (more accurate)")
print("  - gemini-1.0-pro (stable, widely available)")
