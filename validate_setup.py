"""
Validation script to check if everything is set up correctly
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def check_api_key():
    """Check if Gemini API key is set"""
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        print("✓ GEMINI_API_KEY is set")
        return True
    else:
        print("✗ GEMINI_API_KEY is NOT set")
        print("  Set it using:")
        print("    Windows CMD: set GEMINI_API_KEY=your-api-key")
        print("    Windows PowerShell: $env:GEMINI_API_KEY='your-api-key'")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required = ['google.generativeai', 'PIL', 'tqdm']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            missing.append(package)
    
    if missing:
        print("\nInstall missing packages:")
        print("  pip install -r requirements.txt")
        return False
    return True

def check_directories():
    """Check if case directories exist"""
    directories = ['case 0', 'case 1', 'case 2']
    all_exist = True
    
    for directory in directories:
        if os.path.exists(directory):
            # Count images
            image_count = 0
            for root, dirs, files in os.walk(directory):
                image_count += sum(1 for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png')))
            print(f"✓ {directory} exists ({image_count} images)")
        else:
            print(f"✗ {directory} does NOT exist")
            all_exist = False
    
    return all_exist

def check_config():
    """Check if config file exists"""
    if os.path.exists('config.json'):
        print("✓ config.json exists")
        return True
    else:
        print("✗ config.json does NOT exist")
        return False

def main():
    print("=" * 80)
    print("SEAL INSPECTION PIPELINE - SETUP VALIDATION")
    print("=" * 80)
    print()
    
    print("Checking API Key...")
    api_ok = check_api_key()
    print()
    
    print("Checking Dependencies...")
    deps_ok = check_dependencies()
    print()
    
    print("Checking Directories...")
    dirs_ok = check_directories()
    print()
    
    print("Checking Configuration...")
    config_ok = check_config()
    print()
    
    print("=" * 80)
    if api_ok and deps_ok and dirs_ok and config_ok:
        print("✓ ALL CHECKS PASSED - Ready to run!")
        print("\nNext steps:")
        print("  1. Test single image: python quick_start.py")
        print("  2. Run full pipeline: python seal_inspection_pipeline.py")
        print("  3. Batch process: python batch_process.py")
    else:
        print("✗ SOME CHECKS FAILED - Please fix the issues above")
        sys.exit(1)
    print("=" * 80)

if __name__ == "__main__":
    main()
