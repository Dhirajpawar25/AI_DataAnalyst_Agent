#!/usr/bin/env python3
"""
Automated Test Script for AI Analytics Flask Application
Tests: API endpoints, CSV upload, data processing, LLM integration
"""

import os
import sys
import time
import requests
import pandas as pd
import json
from pathlib import Path
import subprocess
from colorama import Fore, Style, init

init(autoreset=True)

# Configuration
FLASK_URL = "http://127.0.0.1:5001"  # Using port 5001 (fresh instance with new code)
OLLAMA_URL = "http://127.0.0.1:11434"
TEST_CSV_PATH = "test_data.csv"
TIMEOUT = 30

class Colors:
    GREEN = Fore.GREEN
    RED = Fore.RED
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    RESET = Style.RESET_ALL

def print_header(text):
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}{Colors.RESET}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")

def print_info(text):
    print(f"{Colors.YELLOW}ℹ {text}{Colors.RESET}")

def create_test_csv():
    """Create a sample CSV file for testing"""
    print_info("Creating test CSV file...")
    
    data = {
        'id': range(1, 101),
        'age': [20 + (i % 60) for i in range(100)],
        'salary': [30000 + (i * 500) for i in range(100)],
        'department': ['Sales', 'IT', 'HR', 'Finance'] * 25,
        'experience': [i % 20 for i in range(100)],
        'performance_score': [i % 100 for i in range(100)]
    }
    
    df = pd.DataFrame(data)
    df.to_csv(TEST_CSV_PATH, index=False)
    print_success(f"Test CSV created: {TEST_CSV_PATH} ({df.shape[0]} rows, {df.shape[1]} columns)")
    return TEST_CSV_PATH

def check_service(url, service_name, timeout=5):
    """Check if a service is running"""
    try:
        response = requests.get(url, timeout=timeout)
        print_success(f"{service_name} is running")
        return True
    except requests.exceptions.ConnectionError:
        print_error(f"{service_name} is NOT running")
        print_info(f"Make sure {service_name} is started before running tests")
        return False
    except Exception as e:
        print_error(f"Error checking {service_name}: {str(e)}")
        return False

def test_health_endpoint():
    """Test the /api/health endpoint"""
    print_header("TESTING HEALTH ENDPOINT")
    
    try:
        response = requests.get(f"{FLASK_URL}/api/health", timeout=TIMEOUT)
        
        if response.status_code == 200:
            data = response.json()
            print_success(f"Health check passed")
            print(f"  Status: {data.get('status')}")
            print(f"  LLM Available: {data.get('llm_available')}")
            return True
        else:
            print_error(f"Health check failed with status {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Health check error: {str(e)}")
        return False

def test_file_upload():
    """Test the /api/upload endpoint with CSV file"""
    print_header("TESTING FILE UPLOAD")
    
    if not os.path.exists(TEST_CSV_PATH):
        create_test_csv()
    
    try:
        with open(TEST_CSV_PATH, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                f"{FLASK_URL}/api/upload",
                files=files,
                timeout=TIMEOUT
            )
        
        if response.status_code == 200:
            data = response.json()
            print_success("CSV file uploaded successfully")
            print(f"  Filename: {data.get('filename')}")
            print(f"  Shape: {data.get('shape')} (rows x columns)")
            print(f"  File Size: {data.get('file_size_kb'):.2f} KB")
            print(f"  Columns: {', '.join(data.get('columns', [])[:5])}...")
            
            # Store filepath for later use
            global uploaded_filepath
            uploaded_filepath = data.get('filepath')
            
            return True, data
        else:
            print_error(f"Upload failed with status {response.status_code}")
            print(f"  Response: {response.text}")
            return False, None
            
    except Exception as e:
        print_error(f"Upload error: {str(e)}")
        return False, None

def test_data_preview(upload_data):
    """Test the data preview from upload response"""
    print_header("TESTING DATA PREVIEW")
    
    if not upload_data:
        print_error("No upload data available")
        return False
    
    try:
        preview = upload_data.get('preview', [])
        columns = upload_data.get('columns', [])
        missing_values = upload_data.get('missing_values', {})
        dtypes = upload_data.get('dtypes', {})
        
        print_success("Data preview retrieved")
        print(f"  Columns: {len(columns)}")
        print(f"  Preview rows: {len(preview)}")
        print(f"  Missing values: {sum(missing_values.values())} total")
        
        print("\n  Column Types:")
        for col, dtype in list(dtypes.items())[:5]:
            print(f"    - {col}: {dtype}")
        
        return True
        
    except Exception as e:
        print_error(f"Preview parsing error: {str(e)}")
        return False

def test_analysis_generation(filepath):
    """Test the /api/generate-analysis endpoint"""
    print_header("TESTING ANALYSIS GENERATION")
    
    try:
        payload = {'filepath': filepath}
        print_info(f"Sending analysis request... (this may take 10-30 seconds)")
        
        response = requests.post(
            f"{FLASK_URL}/api/generate-analysis",
            json=payload,
            timeout=120  # Longer timeout for LLM processing
        )
        
        if response.status_code == 200:
            data = response.json()
            code = data.get('code', '')
            insights = data.get('insights', '')
            
            print_success("Analysis generated successfully")
            print(f"  Code length: {len(code)} characters")
            print(f"  Insights length: {len(insights)} characters")
            
            # Show sample of generated code
            if code:
                print(f"\n  Sample Code (first 200 chars):")
                print(f"    {code[:200]}...")
            
            # Show sample of insights
            if insights:
                print(f"\n  Sample Insights (first 200 chars):")
                print(f"    {insights[:200]}...")
            
            return True
        else:
            print_error(f"Analysis generation failed with status {response.status_code}")
            print(f"  Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print_error("Analysis generation timeout (LLM processing took too long)")
        return False
    except Exception as e:
        print_error(f"Analysis generation error: {str(e)}")
        return False

def run_full_test_suite():
    """Run all tests in sequence"""
    print_header("🧪 AI ANALYTICS APPLICATION TEST SUITE")
    
    results = {}
    
    # Check services
    print_header("CHECKING SERVICES")
    flask_ok = check_service(FLASK_URL, "Flask Application")
    ollama_ok = check_service(OLLAMA_URL, "Ollama Service")
    
    if not flask_ok or not ollama_ok:
        print_error("\n❌ Required services not running!")
        print_info("Start Flask in one terminal: python app_flask.py")
        print_info("Start Ollama in another terminal: ollama serve")
        return False
    
    # Test health endpoint
    results['health'] = test_health_endpoint()
    
    # Test file upload
    upload_ok, upload_data = test_file_upload()
    results['upload'] = upload_ok
    
    if upload_ok and upload_data:
        # Test data preview
        results['preview'] = test_data_preview(upload_data)
        
        # Test analysis generation
        filepath = upload_data.get('filepath')
        if filepath:
            results['analysis'] = test_analysis_generation(filepath)
    else:
        print_error("Skipping preview and analysis tests due to upload failure")
        results['preview'] = False
        results['analysis'] = False
    
    # Print summary
    print_header("📊 TEST RESULTS SUMMARY")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = f"{Colors.GREEN}PASSED{Colors.RESET}" if result else f"{Colors.RED}FAILED{Colors.RESET}"
        print(f"  {test_name.ljust(15)} : {status}")
    
    print(f"\n  {Colors.BLUE}Total: {passed}/{total} tests passed{Colors.RESET}")
    
    if passed == total:
        print(f"\n{Colors.GREEN}{'='*60}")
        print(f"  ✓ ALL TESTS PASSED! Application is working correctly!")
        print(f"{'='*60}{Colors.RESET}\n")
        return True
    else:
        print(f"\n{Colors.RED}{'='*60}")
        print(f"  ✗ Some tests failed. Check the details above.")
        print(f"{'='*60}{Colors.RESET}\n")
        return False

def main():
    """Main test execution"""
    try:
        success = run_full_test_suite()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Tests interrupted by user{Colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
