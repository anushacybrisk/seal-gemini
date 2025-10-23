"""
Quick start script for testing the pipeline with a single image
"""
import os
import sys
import json
from dotenv import load_dotenv
from seal_inspection_pipeline import analyze_image_with_gemini

# Load environment variables from .env file
load_dotenv()

def test_single_image(image_path):
    """Test pipeline with a single image"""
    if not os.path.exists(image_path):
        print(f"Error: Image not found: {image_path}")
        return None
    
    print(f"Analyzing: {image_path}")
    print("-" * 80)
    
    result = analyze_image_with_gemini(image_path)
    
    if result:
        print("\n✓ Analysis Complete!")
        print("\nRESULT:")
        print(json.dumps(result, indent=2))
        
        # Save result
        output_path = os.path.splitext(image_path)[0] + "_test_result.json"
        with open(output_path, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\n✓ Saved to: {output_path}")
        
        return result
    else:
        print("\n✗ Analysis failed")
        return None

def main():
    if not os.getenv("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable not set")
        print("\nSet it using:")
        print("  Windows CMD: set GEMINI_API_KEY=your-api-key")
        print("  Windows PowerShell: $env:GEMINI_API_KEY='your-api-key'")
        sys.exit(1)
    
    # Default test image
    test_images = [
        "case 0/frame_00038.jpg",
        "case 1/subcase 1/frame_00023.jpg",
        "case 2/subcase 1/frame_00012.jpg"
    ]
    
    if len(sys.argv) > 1:
        # Use provided image path
        image_path = sys.argv[1]
        test_single_image(image_path)
    else:
        # Test with first available default image
        print("No image path provided. Testing with default images...\n")
        for img in test_images:
            if os.path.exists(img):
                test_single_image(img)
                break
        else:
            print("No default test images found.")
            print("\nUsage: python quick_start.py <image_path>")
            print("Example: python quick_start.py 'case 1/subcase 1/frame_00023.jpg'")

if __name__ == "__main__":
    main()
