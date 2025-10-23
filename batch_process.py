"""
Batch processing script with progress tracking and error handling
"""
import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from seal_inspection_pipeline import analyze_image_with_gemini, create_few_shot_prompt
from tqdm import tqdm

# Load environment variables from .env file
load_dotenv()

def load_config(config_path="config.json"):
    """Load configuration from JSON file"""
    with open(config_path, 'r') as f:
        return json.load(f)

def collect_all_images(base_dir, supported_formats):
    """Collect all image files from directory tree"""
    images = []
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if any(file.lower().endswith(fmt) for fmt in supported_formats):
                images.append(os.path.join(root, file))
    return images

def batch_process_with_progress(config_path="config.json"):
    """Process all images with progress bar and error handling"""
    config = load_config(config_path)
    
    # Collect all images
    all_images = []
    for case_dir in config['case_directories']:
        if os.path.exists(case_dir):
            images = collect_all_images(case_dir, config['supported_image_formats'])
            all_images.extend(images)
    
    print(f"Found {len(all_images)} images to process")
    
    # Create output directory
    Path(config['output_directory']).mkdir(exist_ok=True)
    
    results = {}
    failed = []
    
    # Process with progress bar
    for image_path in tqdm(all_images, desc="Processing images"):
        relative_path = os.path.relpath(image_path)
        
        retry_count = 0
        success = False
        
        while retry_count < config['max_retries'] and not success:
            try:
                result = analyze_image_with_gemini(image_path, config['model_name'])
                
                if result:
                    results[relative_path] = result
                    
                    # Save individual result if configured
                    if config['save_individual_results']:
                        json_filename = os.path.splitext(image_path)[0] + "_result.json"
                        with open(json_filename, 'w') as f:
                            json.dump(result, f, indent=2)
                    
                    success = True
                else:
                    retry_count += 1
                    time.sleep(1)
            
            except Exception as e:
                retry_count += 1
                if retry_count >= config['max_retries']:
                    failed.append({'path': relative_path, 'error': str(e)})
                time.sleep(1)
    
    # Save summary
    if config['generate_summary_report']:
        summary_path = os.path.join(config['output_directory'], "inspection_summary.json")
        with open(summary_path, 'w') as f:
            json.dump({
                'total_processed': len(results),
                'total_failed': len(failed),
                'results': results,
                'failed': failed
            }, f, indent=2)
        print(f"\n✓ Summary saved: {summary_path}")
    
    # Generate text report
    if config['generate_text_report']:
        generate_detailed_report(results, failed, config)
    
    # Print statistics
    print("\n" + "=" * 80)
    print("PROCESSING COMPLETE")
    print("=" * 80)
    print(f"Successfully processed: {len(results)}")
    print(f"Failed: {len(failed)}")
    
    if failed:
        print("\nFailed images:")
        for item in failed:
            print(f"  - {item['path']}: {item['error']}")
    
    return results, failed

def generate_detailed_report(results, failed, config):
    """Generate comprehensive text report with statistics"""
    output_path = os.path.join(config['output_directory'], "detailed_report.txt")
    
    with open(output_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("SEAL INSPECTION DETAILED REPORT\n")
        f.write("=" * 80 + "\n\n")
        
        # Overall statistics
        total = len(results)
        no_seal = sum(1 for r in results.values() if not r.get('seal_detected', False))
        proper = sum(1 for r in results.values() if r.get('final_result') == 'connection proper')
        not_proper = sum(1 for r in results.values() if r.get('final_result') == 'connection not proper')
        
        f.write("OVERALL STATISTICS\n")
        f.write("-" * 80 + "\n")
        f.write(f"Total Images Analyzed: {total}\n")
        f.write(f"Failed to Process: {len(failed)}\n")
        f.write(f"No Seal Found: {no_seal} ({no_seal/total*100:.1f}%)\n")
        f.write(f"Connection Proper (SECURED): {proper} ({proper/total*100:.1f}%)\n")
        f.write(f"Connection Not Proper: {not_proper} ({not_proper/total*100:.1f}%)\n\n")
        
        # Case-wise breakdown
        case_0 = [r for r in results.values() if not r.get('seal_detected', False)]
        case_1 = [r for r in results.values() if r.get('case_detected') == 'case_1']
        case_2 = [r for r in results.values() if r.get('case_detected') == 'case_2']
        
        f.write("CASE-WISE BREAKDOWN\n")
        f.write("-" * 80 + "\n")
        f.write(f"Case 0 (No Seal): {len(case_0)}\n")
        f.write(f"Case 1 (Component Connections): {len(case_1)}\n")
        f.write(f"  - Secured: {sum(1 for r in case_1 if r.get('final_result') == 'connection proper')}\n")
        f.write(f"  - Not Secured: {sum(1 for r in case_1 if r.get('final_result') == 'connection not proper')}\n")
        f.write(f"Case 2 (Two Nuts): {len(case_2)}\n")
        f.write(f"  - Secured: {sum(1 for r in case_2 if r.get('final_result') == 'connection proper')}\n")
        f.write(f"  - Not Secured: {sum(1 for r in case_2 if r.get('final_result') == 'connection not proper')}\n\n")
        
        # Wire status breakdown
        flared = sum(1 for r in results.values() if r.get('wire_status') == 'flared')
        intact = sum(1 for r in results.values() if r.get('wire_status') == 'intact')
        
        f.write("WIRE STATUS\n")
        f.write("-" * 80 + "\n")
        f.write(f"Flared: {flared}\n")
        f.write(f"Intact: {intact}\n\n")
        
        f.write("=" * 80 + "\n\n")
        
        # Detailed results per image
        f.write("DETAILED RESULTS\n")
        f.write("=" * 80 + "\n\n")
        
        for image_path, result in sorted(results.items()):
            f.write(f"Image: {image_path}\n")
            f.write(f"  Seal Detected: {result.get('seal_detected', 'N/A')}\n")
            
            if result.get('seal_detected'):
                f.write(f"  Wire Status: {result.get('wire_status', 'N/A')}\n")
                f.write(f"  Case: {result.get('case_detected', 'N/A')}\n")
                f.write(f"  Final Result: {result.get('final_result', 'N/A')}\n")
                
                conn_summary = result.get('connection_summary', {})
                f.write(f"  Status: {conn_summary.get('connection_status', 'N/A')}\n")
                f.write(f"  Connections Detected: {', '.join(conn_summary.get('connections_detected', [])) or 'None'}\n")
                f.write(f"  Connections Missing: {', '.join(conn_summary.get('connections_missing', [])) or 'None'}\n")
                f.write(f"  Confidence: {conn_summary.get('total_confidence', 'N/A')}\n")
            else:
                f.write(f"  Final Result: {result.get('final_result', 'N/A')}\n")
            
            f.write("\n" + "-" * 80 + "\n\n")
        
        # Failed images
        if failed:
            f.write("\nFAILED TO PROCESS\n")
            f.write("=" * 80 + "\n")
            for item in failed:
                f.write(f"Image: {item['path']}\n")
                f.write(f"  Error: {item['error']}\n\n")
    
    print(f"✓ Detailed report saved: {output_path}")

if __name__ == "__main__":
    import sys
    
    if not os.getenv("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable not set")
        print("Set it using:")
        print("  Windows CMD: set GEMINI_API_KEY=your-api-key")
        print("  Windows PowerShell: $env:GEMINI_API_KEY='your-api-key'")
        sys.exit(1)
    
    print("Starting Batch Processing Pipeline...")
    print("=" * 80)
    
    results, failed = batch_process_with_progress()
    
    print("\nPipeline completed!")
