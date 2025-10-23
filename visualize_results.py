"""
Visualization script for inspection results
"""
import json
import os
from collections import Counter

def load_results(summary_path="results/inspection_summary.json"):
    """Load inspection results from summary file"""
    if not os.path.exists(summary_path):
        print(f"Error: {summary_path} not found")
        print("Run the pipeline first: python batch_process.py")
        return None
    
    with open(summary_path, 'r') as f:
        data = json.load(f)
    
    return data.get('results', {})

def print_statistics(results):
    """Print comprehensive statistics"""
    print("=" * 80)
    print("SEAL INSPECTION STATISTICS")
    print("=" * 80)
    print()
    
    total = len(results)
    
    # Seal detection
    seal_detected = sum(1 for r in results.values() if r.get('seal_detected', False))
    no_seal = total - seal_detected
    
    print(f"Total Images: {total}")
    print(f"  Seal Detected: {seal_detected} ({seal_detected/total*100:.1f}%)")
    print(f"  No Seal Found: {no_seal} ({no_seal/total*100:.1f}%)")
    print()
    
    # Final results
    proper = sum(1 for r in results.values() if r.get('final_result') == 'connection proper')
    not_proper = sum(1 for r in results.values() if r.get('final_result') == 'connection not proper')
    
    print("Connection Status:")
    print(f"  ✓ SECURED (Proper): {proper} ({proper/total*100:.1f}%)")
    print(f"  ✗ NOT SECURED (Not Proper): {not_proper} ({not_proper/total*100:.1f}%)")
    print()
    
    # Case breakdown
    cases = Counter(r.get('case_detected', 'N/A') for r in results.values() if r.get('seal_detected'))
    
    print("Case Distribution:")
    for case, count in sorted(cases.items()):
        print(f"  {case}: {count}")
    print()
    
    # Wire status
    wire_statuses = Counter(r.get('wire_status', 'N/A') for r in results.values() if r.get('seal_detected'))
    
    print("Wire Status:")
    for status, count in sorted(wire_statuses.items()):
        print(f"  {status}: {count}")
    print()
    
    # Case 1 analysis
    case_1_results = [r for r in results.values() if r.get('case_detected') == 'case_1']
    if case_1_results:
        print("Case 1 Detailed Analysis:")
        case_1_secured = sum(1 for r in case_1_results if r.get('final_result') == 'connection proper')
        print(f"  Total: {len(case_1_results)}")
        print(f"  Secured: {case_1_secured} ({case_1_secured/len(case_1_results)*100:.1f}%)")
        
        # Connection patterns
        all_connections = []
        for r in case_1_results:
            conns = r.get('connection_summary', {}).get('connections_detected', [])
            all_connections.append(tuple(sorted(conns)))
        
        connection_patterns = Counter(all_connections)
        print(f"  Connection Patterns:")
        for pattern, count in connection_patterns.most_common():
            pattern_str = ', '.join(pattern) if pattern else 'None'
            print(f"    {pattern_str}: {count}")
        print()
    
    # Case 2 analysis
    case_2_results = [r for r in results.values() if r.get('case_detected') == 'case_2']
    if case_2_results:
        print("Case 2 Detailed Analysis:")
        case_2_secured = sum(1 for r in case_2_results if r.get('final_result') == 'connection proper')
        print(f"  Total: {len(case_2_results)}")
        print(f"  Secured (Both Nuts): {case_2_secured} ({case_2_secured/len(case_2_results)*100:.1f}%)")
        print()
    
    # Confidence distribution
    confidences = [r.get('connection_summary', {}).get('total_confidence', 0) 
                   for r in results.values() if r.get('seal_detected')]
    
    if confidences:
        avg_confidence = sum(confidences) / len(confidences)
        high_conf = sum(1 for c in confidences if c >= 0.89)
        medium_conf = sum(1 for c in confidences if 0.5 <= c < 0.89)
        low_conf = sum(1 for c in confidences if c < 0.5)
        
        print("Confidence Distribution:")
        print(f"  Average: {avg_confidence:.2f}")
        print(f"  High (≥0.89): {high_conf}")
        print(f"  Medium (0.5-0.89): {medium_conf}")
        print(f"  Low (<0.5): {low_conf}")
        print()

def list_problematic_cases(results, min_confidence=0.5):
    """List cases that need manual review"""
    print("=" * 80)
    print("CASES REQUIRING MANUAL REVIEW")
    print("=" * 80)
    print()
    
    problematic = []
    
    for img_path, result in results.items():
        if not result.get('seal_detected'):
            continue
        
        confidence = result.get('connection_summary', {}).get('total_confidence', 0)
        final_result = result.get('final_result')
        
        # Low confidence or not proper connection
        if confidence < min_confidence or final_result == 'connection not proper':
            problematic.append({
                'path': img_path,
                'confidence': confidence,
                'result': final_result,
                'case': result.get('case_detected'),
                'missing': result.get('connection_summary', {}).get('connections_missing', [])
            })
    
    if not problematic:
        print("✓ No problematic cases found!")
        return
    
    # Sort by confidence (lowest first)
    problematic.sort(key=lambda x: x['confidence'])
    
    print(f"Found {len(problematic)} cases requiring review:\n")
    
    for i, case in enumerate(problematic, 1):
        print(f"{i}. {case['path']}")
        print(f"   Case: {case['case']}")
        print(f"   Result: {case['result']}")
        print(f"   Confidence: {case['confidence']:.2f}")
        if case['missing']:
            print(f"   Missing Connections: {', '.join(case['missing'])}")
        print()

def export_summary_csv(results, output_path="results/summary.csv"):
    """Export summary to CSV"""
    import csv
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            'Image Path', 'Seal Detected', 'Case', 'Wire Status',
            'Final Result', 'Connection Status', 'Confidence',
            'Connections Detected', 'Connections Missing'
        ])
        
        for img_path, result in sorted(results.items()):
            seal_detected = result.get('seal_detected', False)
            
            if seal_detected:
                conn_summary = result.get('connection_summary', {})
                writer.writerow([
                    img_path,
                    'Yes',
                    result.get('case_detected', ''),
                    result.get('wire_status', ''),
                    result.get('final_result', ''),
                    conn_summary.get('connection_status', ''),
                    conn_summary.get('total_confidence', ''),
                    ', '.join(conn_summary.get('connections_detected', [])),
                    ', '.join(conn_summary.get('connections_missing', []))
                ])
            else:
                writer.writerow([
                    img_path,
                    'No',
                    '', '', result.get('final_result', ''),
                    '', '', '', ''
                ])
    
    print(f"✓ CSV exported to: {output_path}")

def main():
    """Main visualization function"""
    results = load_results()
    
    if not results:
        return
    
    print()
    print_statistics(results)
    print()
    list_problematic_cases(results)
    print()
    
    # Export CSV
    export_summary_csv(results)
    print()
    
    print("=" * 80)
    print("Visualization complete!")
    print("=" * 80)

if __name__ == "__main__":
    main()
