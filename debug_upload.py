#!/usr/bin/env python3
"""Debug script to test file upload with detailed output"""

import requests
import pandas as pd
import os
import json

# Create test CSV
print("Creating test CSV...")
test_data = {
    'id': range(1, 11),
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Henry', 'Ivy', 'Jack'],
    'age': [25, 30, 35, 28, 32, 27, 29, 31, 26, 33]
}
df = pd.DataFrame(test_data)
df.to_csv('debug_test.csv', index=False)
print(f"Created debug_test.csv with {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Columns: {df.columns.tolist()}")

# Test upload
print("\n" + "="*60)
print("Testing file upload...")
print("="*60)

with open('debug_test.csv', 'rb') as f:
    print(f"File name: {f.name}")
    print(f"File mode: {f.mode}")
    
    # Create files dict
    files = {'file': f}
    
    # Print what we're sending
    print(f"\nSending to: http://localhost:5000/api/upload")
    print(f"File object type: {type(f)}")
    
    # Send request
    response = requests.post(
        'http://localhost:5000/api/upload',
        files=files,
        timeout=30
    )

print(f"\nResponse Status: {response.status_code}")
print(f"Response Headers: {dict(response.headers)}")
print(f"Response Body:")
print(json.dumps(response.json(), indent=2))

# Also test with just the filename
print("\n" + "="*60)
print("Testing file open and close...")
print("="*60)

f = open('debug_test.csv', 'rb')
print(f"File: {f.name}")
print(f"Filename attr exists: {hasattr(f, 'filename')}")
print(f"Name lower: {f.name.lower()}")
print(f"Ends with .csv: {f.name.lower().endswith('.csv')}")
f.close()

# Check what werkzeug FileStorage looks like
print("\n" + "="*60)
print("Testing werkzeug FileStorage...")
print("="*60)

from werkzeug.datastructures import FileStorage
with open('debug_test.csv', 'rb') as f:
    file_storage = FileStorage(
        stream=f,
        filename='debug_test.csv',
        content_type='text/csv'
    )
    print(f"FileStorage.filename: {file_storage.filename}")
    print(f"filename.lower().endswith('.csv'): {file_storage.filename.lower().endswith('.csv')}")

print("\nDebug complete!")
