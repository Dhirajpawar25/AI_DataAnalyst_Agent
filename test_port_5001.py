#!/usr/bin/env python3
"""Debug script to test file upload on port 5001"""

import requests
import pandas as pd
import os
import json

# Create test CSV if it doesn't exist
if not os.path.exists('test_simple.csv'):
    print("Creating simple test CSV...")
    test_data = {
        'id': [1, 2, 3, 4, 5],
        'value': [10, 20, 30, 40, 50]
    }
    df = pd.DataFrame(test_data)
    df.to_csv('test_simple.csv', index=False)
    print(f"Created test_simple.csv")

print("\n" + "="*60)
print("Testing file upload to FLASK_PORT=5001...")
print("="*60)

# Test upload on port 5001
url = 'http://localhost:5001/api/upload'
print(f"\nURL: {url}")

with open('test_simple.csv', 'rb') as f:
    files = {'file': f}
    try:
        response = requests.post(url, files=files, timeout=30)
        
        print(f"\nResponse Status: {response.status_code}")
        if response.status_code == 200:
            print("✓ Upload SUCCESSFUL!")
            data = response.json()
            print(json.dumps(data, indent=2))
        else:
            print("✗ Upload FAILED")
            print(f"Response: {response.json()}")
    except Exception as e:
        print(f"✗ Error: {e}")
