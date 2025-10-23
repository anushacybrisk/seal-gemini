import os
import json
import base64
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def encode_image(image_path):
    """Encode image to base64 for Gemini API"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def load_image_for_gemini(image_path):
    """Load image file for Gemini"""
    from PIL import Image
    return Image.open(image_path)

def create_few_shot_prompt():
    """Create comprehensive few-shot prompt with examples"""
    prompt = """You are an expert seal inspection AI. Analyze the image and return a JSON response following the exact structure below.

## VISUAL COLOR & OBJECT DEFINITIONS

1. **Black Seal Box**: Black colored box at one end of metallic wire. Must be visible.
2. **Metallic Wire**: Silver/gray thin wire connecting components.
   - "flared": Wire end is frayed/broken/split into strands
   - "intact": Wire is smooth, continuous, unbroken
3. **Tarpaulin (Yellow)**: Bright yellow plastic/fabric with metal grommet (silver border ring).
   - Wire must pierce through tarpaulin or pass through grommet hole
4. **Rope (Blue)**: Blue nylon/braided rope.
   - Wire must wrap at least once around the rope
5. **Nut (Steel/Rusted)**: Metallic silver-gray or rusty orange-brown, hexagonal/round with central hole.
   - Wire must pass through the nut's central hole

## INSPECTION LOGIC

### STEP 1: Detect Seal (Case 0)
- Check if black seal box is visible
- If NOT found → return: {"seal_detected": false, "final_result": "no seal found"}
- If found → check wire_status ("flared" or "intact") and continue

### STEP 2: Identify Components & Case Type
Detect which components are present:
- black_seal_box (always true if seal detected)
- tarpaulin (yellow)
- rope (blue)  
- nut (steel/rusty)

**Case Classification:**
- **Case 1**: Tarpaulin, Rope, and/or Nut present (any combination)
- **Case 2**: Exactly TWO nuts + black seal box (no tarpaulin, no rope)

### STEP 3: Connection Validation

**For Case 1** (7 valid configurations):
1. Only Tarpaulin connected
2. Only Rope connected
3. Only Nut connected
4. Rope + Nut (no Tarpaulin)
5. Tarpaulin + Nut (no Rope)
6. Rope + Tarpaulin (no Nut)
7. **SECURED**: All three (Tarpaulin + Rope + Nut)

Check each connection:
- wire_through_tarpaulin: Wire enters and exits through hole/grommet in yellow tarpaulin
- wire_around_rope: Wire loops at least once around blue rope
- wire_through_nut: Wire passes through nut's central hole

**For Case 2**:
1. Wire through nut 1 only
2. Wire through nut 2 only
3. **SECURED**: Wire through BOTH nuts

Check:
- wire_connects_two_nuts: Wire enters and exits both separate nuts

### STEP 4: Final Result
- **"connection proper"**: All required connections for the case are secured (confidence ≥ 0.89)
- **"connection not proper"**: Missing one or more required connections

---

## FEW-SHOT EXAMPLES

### Example 1: Case 0 - No Seal Found
**Image Description**: Container with no visible black seal box
**Expected Output**:
```json
{
  "seal_detected": false,
  "final_result": "no seal found"
}
```

### Example 2: Case 1 - Only Tarpaulin Connected (Not Secured)
**Image Description**: Black seal, flared wire, yellow tarpaulin with grommet, blue rope, rusty nut. Wire passes through tarpaulin but not rope or nut.
**Expected Output**:
```json
{
  "seal_detected": true,
  "wire_status": "flared",
  "case_detected": "case_1",
  "components_detected": {
    "tarpaulin": true,
    "rope": true,
    "nut": true,
    "black_seal_box": true
  },
  "connection_checks": {
    "wire_through_tarpaulin": {
      "confidence": 0.95,
      "result": "pass",
      "reason": "Wire clearly passes through a hole/piercing in the yellow tarpaulin fabric."
    },
    "wire_around_rope": {
      "confidence": 0.12,
      "result": "fail",
      "reason": "Wire is visible near but does not loop around the blue rope."
    },
    "wire_through_nut": {
      "confidence": 0.05,
      "result": "fail",
      "reason": "Wire does not pass through the central hole of the rusty-orange nut."
    },
    "wire_connects_two_nuts": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "Case 1 configuration."
    }
  },
  "connection_summary": {
    "connections_detected": ["tarpaulin"],
    "connections_missing": ["rope", "nut"],
    "total_confidence": 0.37,
    "connection_status": "not secured"
  },
  "final_result": "connection not proper",
  "threshold_used": 0.89
}
```

### Example 3: Case 1 - Only Rope Connected (Not Secured)
**Image Description**: Black seal, flared wire, yellow tarpaulin, blue rope, steel nut. Wire loops around rope but doesn't pierce tarpaulin or pass through nut.
**Expected Output**:
```json
{
  "seal_detected": true,
  "wire_status": "flared",
  "case_detected": "case_1",
  "components_detected": {
    "tarpaulin": true,
    "rope": true,
    "nut": true,
    "black_seal_box": true
  },
  "connection_checks": {
    "wire_through_tarpaulin": {
      "confidence": 0.15,
      "result": "fail",
      "reason": "Wire is near the yellow tarpaulin but does not pierce through a hole or grommet."
    },
    "wire_around_rope": {
      "confidence": 0.92,
      "result": "pass",
      "reason": "Wire loops at least once around the visible portion of the blue rope."
    },
    "wire_through_nut": {
      "confidence": 0.08,
      "result": "fail",
      "reason": "Wire does not enter and exit the central hole of the steel nut."
    },
    "wire_connects_two_nuts": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "Case 1 configuration."
    }
  },
  "connection_summary": {
    "connections_detected": ["rope"],
    "connections_missing": ["tarpaulin", "nut"],
    "total_confidence": 0.38,
    "connection_status": "not secured"
  },
  "final_result": "connection not proper",
  "threshold_used": 0.89
}
```

### Example 4: Case 1 - ALL CONNECTED (SECURED)
**Image Description**: Black seal, flared wire, yellow tarpaulin with grommet, blue rope, steel nut. Wire passes through tarpaulin grommet, loops around rope, and passes through nut.
**Expected Output**:
```json
{
  "seal_detected": true,
  "wire_status": "flared",
  "case_detected": "case_1",
  "components_detected": {
    "tarpaulin": true,
    "rope": true,
    "nut": true,
    "black_seal_box": true
  },
  "connection_checks": {
    "wire_through_tarpaulin": {
      "confidence": 0.90,
      "result": "pass",
      "reason": "Wire appears to pass through the grommet in the yellow tarpaulin."
    },
    "wire_around_rope": {
      "confidence": 0.93,
      "result": "pass",
      "reason": "Wire loops around the blue rope, securing it firmly."
    },
    "wire_through_nut": {
      "confidence": 0.95,
      "result": "pass",
      "reason": "Wire passes through the steel nut's center hole with visible tension."
    },
    "wire_connects_two_nuts": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "Only one nut is present, standard Case 1 setup."
    }
  },
  "connection_summary": {
    "connections_detected": ["tarpaulin", "rope", "nut"],
    "connections_missing": [],
    "total_confidence": 0.93,
    "connection_status": "secured"
  },
  "final_result": "connection proper",
  "threshold_used": 0.89
}
```

### Example 5: Case 2 - Only One Nut Connected (Not Secured)
**Image Description**: Black seal, flared wire, two nuts visible. Wire passes through right nut only, not through left nut.
**Expected Output**:
```json
{
  "seal_detected": true,
  "wire_status": "flared",
  "case_detected": "case_2",
  "components_detected": {
    "tarpaulin": false,
    "rope": false,
    "nut": true,
    "black_seal_box": true
  },
  "connection_checks": {
    "wire_through_tarpaulin": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "No yellow tarpaulin visible in Case 2."
    },
    "wire_around_rope": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "No blue rope visible in Case 2."
    },
    "wire_through_nut": {
      "confidence": 0.90,
      "result": "not_applicable",
      "reason": "Not applicable in Case 2."
    },
    "wire_connects_two_nuts": {
      "confidence": 0.14,
      "result": "fail",
      "reason": "Wire does not pass through both nuts; only one nut is connected."
    }
  },
  "connection_summary": {
    "connections_detected": ["nut_right"],
    "connections_missing": ["nut_left"],
    "total_confidence": 0.52,
    "connection_status": "not secured"
  },
  "final_result": "connection not proper",
  "threshold_used": 0.89
}
```

### Example 6: Case 2 - BOTH NUTS CONNECTED (SECURED)
**Image Description**: Black seal, flared wire, two nuts. Wire passes through both left and right nuts clearly.
**Expected Output**:
```json
{
  "seal_detected": true,
  "wire_status": "flared",
  "case_detected": "case_2",
  "components_detected": {
    "tarpaulin": false,
    "rope": false,
    "nut": true,
    "black_seal_box": true
  },
  "connection_checks": {
    "wire_through_tarpaulin": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "No yellow tarpaulin visible in Case 2."
    },
    "wire_around_rope": {
      "confidence": 0.0,
      "result": "not_applicable",
      "reason": "No blue rope visible in Case 2."
    },
    "wire_through_nut": {
      "confidence": 0.90,
      "result": "not_applicable",
      "reason": "Not applicable in Case 2."
    },
    "wire_connects_two_nuts": {
      "confidence": 0.92,
      "result": "pass",
      "reason": "Wire passes through both nuts. The connection appears secure."
    }
  },
  "connection_summary": {
    "connections_detected": ["nut_right", "nut_left"],
    "connections_missing": [],
    "total_confidence": 0.89,
    "connection_status": "secured"
  },
  "final_result": "connection proper",
  "threshold_used": 0.89
}
```

---

## YOUR TASK
Analyze the provided image and return ONLY valid JSON following the exact structure shown in the examples above. Be precise with confidence scores (0.0 to 1.0) and detailed reasons.
"""
    return prompt

def analyze_image_with_gemini(image_path, model_name="gemini-2.5-flash"):
    """Analyze single image using Gemini API with few-shot prompt"""
    try:
        model = genai.GenerativeModel(model_name)
        image = load_image_for_gemini(image_path)
        prompt = create_few_shot_prompt()
        
        response = model.generate_content([prompt, image])
        
        # Extract JSON from response
        response_text = response.text.strip()
        
        # Remove markdown code blocks if present
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.startswith("```"):
            response_text = response_text[3:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        result = json.loads(response_text.strip())
        return result
    
    except Exception as e:
        print(f"Error analyzing {image_path}: {str(e)}")
        return None

def process_directory(directory_path, output_dir="results"):
    """Process all images in a directory and subdirectories"""
    Path(output_dir).mkdir(exist_ok=True)
    results = {}
    
    for root, dirs, files in os.walk(directory_path):
        image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        for image_file in image_files:
            image_path = os.path.join(root, image_file)
            relative_path = os.path.relpath(image_path, directory_path)
            
            print(f"Processing: {relative_path}")
            
            result = analyze_image_with_gemini(image_path)
            
            if result:
                # Save individual result
                json_filename = os.path.splitext(image_file)[0] + "_result.json"
                json_path = os.path.join(root, json_filename)
                
                with open(json_path, 'w') as f:
                    json.dump(result, f, indent=2)
                
                results[relative_path] = result
                print(f"✓ Saved: {json_path}")
            else:
                print(f"✗ Failed: {relative_path}")
    
    # Save summary report
    summary_path = os.path.join(output_dir, "inspection_summary.json")
    with open(summary_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Summary saved: {summary_path}")
    return results

def generate_report(results, output_path="results/inspection_report.txt"):
    """Generate human-readable inspection report"""
    with open(output_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("SEAL INSPECTION REPORT\n")
        f.write("=" * 80 + "\n\n")
        
        total = len(results)
        no_seal = sum(1 for r in results.values() if not r.get('seal_detected', False))
        proper = sum(1 for r in results.values() if r.get('final_result') == 'connection proper')
        not_proper = sum(1 for r in results.values() if r.get('final_result') == 'connection not proper')
        
        f.write(f"Total Images Analyzed: {total}\n")
        f.write(f"No Seal Found: {no_seal}\n")
        f.write(f"Connection Proper: {proper}\n")
        f.write(f"Connection Not Proper: {not_proper}\n\n")
        f.write("=" * 80 + "\n\n")
        
        for image_path, result in results.items():
            f.write(f"Image: {image_path}\n")
            f.write(f"  Seal Detected: {result.get('seal_detected', 'N/A')}\n")
            
            if result.get('seal_detected'):
                f.write(f"  Wire Status: {result.get('wire_status', 'N/A')}\n")
                f.write(f"  Case: {result.get('case_detected', 'N/A')}\n")
                f.write(f"  Final Result: {result.get('final_result', 'N/A')}\n")
                
                conn_summary = result.get('connection_summary', {})
                f.write(f"  Connections Detected: {', '.join(conn_summary.get('connections_detected', []))}\n")
                f.write(f"  Connections Missing: {', '.join(conn_summary.get('connections_missing', []))}\n")
                f.write(f"  Total Confidence: {conn_summary.get('total_confidence', 'N/A')}\n")
            else:
                f.write(f"  Final Result: {result.get('final_result', 'N/A')}\n")
            
            f.write("\n" + "-" * 80 + "\n\n")
    
    print(f"✓ Report saved: {output_path}")

def main():
    """Main pipeline execution"""
    import sys
    
    if not GEMINI_API_KEY:
        print("Error: GEMINI_API_KEY environment variable not set")
        print("Set it using: export GEMINI_API_KEY='your-api-key'")
        sys.exit(1)
    
    # Process all cases
    workspace_dir = "."
    
    print("Starting Seal Inspection Pipeline...")
    print("=" * 80)
    
    results = process_directory(workspace_dir)
    
    print("\nGenerating report...")
    generate_report(results)
    
    print("\n" + "=" * 80)
    print("Pipeline completed successfully!")
    print(f"Total images processed: {len(results)}")

if __name__ == "__main__":
    main()
