# AI Data Analyst Project - Interview Explanation Guide

## Project Overview

**Project Name:** AI Data Analyst  
**Tech Stack:** Flask, Python, Ollama (Local LLM), LangChain, Docker  
**Purpose:** Automated EDA and Python code generation from CSV files  
**Deployment:** Google Cloud Run  

---

## What This Project Does (Elevator Pitch)

```
"I built an AI-powered web application that takes CSV files as input 
and automatically generates Exploratory Data Analysis (EDA) code 
using a local LLM. Users can:

1. Upload a CSV file
2. Preview their data
3. Click 'Generate Code'
4. Get Python code for analysis
5. Download ready-to-use analysis scripts

The app uses Flask for the backend, Ollama for local LLM inference,
and LangChain to connect them. It's containerized with Docker 
and deployed to Google Cloud Run for scalability."
```

---

## Architecture Explanation

### System Design

```
User Browser
    ↓
┌─────────────────────────────────────┐
│  Flask Web Application (app_flask.py)
│  ├─ Routes (@app.route)
│  │  ├─ GET /               (home page)
│  │  ├─ POST /upload        (csv upload)
│  │  ├─ POST /generate      (LLM request)
│  │  └─ GET /download       (code download)
│  │
│  ├─ CSV Processing
│  │  └─ read_csv() → data_preview()
│  │
│  └─ LLM Integration
│     └─ LangChain → Ollama
│
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Ollama (Local LLM)
│  - Runs locally (HTTP port 11434)
│  - No API keys needed
│  - Offline capability
│
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  File Storage
│  ├─ uploads/   (user CSVs)
│  └─ outputs/   (generated code)
│
└─────────────────────────────────────┘
```

### Why This Architecture?

**Flask over FastAPI/Django:**
```
Flask:
✓ Lightweight - only what we need
✓ Easy to understand - good for interviews
✓ Perfect for MVP projects
✓ Great documentation

Why NOT FastAPI:
- Overkill for simple upload/generate pattern
- More complex type hints
- Learning curve steeper

Why NOT Django:
- Too heavy for this use case
- Unnecessary ORM/admin features
- Slower development time
```

**Ollama over OpenAI API:**
```
Local LLM (Ollama):
✓ Privacy - data never leaves your machine
✓ Cost - completely free
✓ Offline - works without internet
✓ Learning - understand LLM inference

Cloud API (OpenAI/Anthropic):
✗ Privacy concerns - data sent to external servers
✗ Cost - pay per API call
✗ Rate limits
✗ Dependency on internet
```

**LangChain for LLM Integration:**
```
What LangChain does:
- Provides abstraction layer for LLMs
- Handles prompt formatting
- Memory management (optional)
- Tool calling interface

Why use it:
✓ Easy to swap LLMs later
✓ Built-in prompt templates
✓ Clean API
✓ Industry standard

How we use it:
from langchain.llms import Ollama
llm = Ollama(model="mistral")
response = llm(prompt)
```

---

## Code Walkthrough

### 1. Flask App Structure

```python
# app_flask.py (simplified overview)

from flask import Flask, render_template, request, jsonify, send_file
from langchain.llms import Ollama
import pandas as pd
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Initialize Ollama LLM
llm = Ollama(model="mistral", base_url="http://localhost:11434")
```

**Key Config Decisions:**

```python
# 1. Upload folder configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
# - Separates user uploads from app code
# - Easy to backup, clean, or move

# 2. MAX_CONTENT_LENGTH = 16MB
# - Prevents DOS attacks
# - Balances usability (most CSVs < 10MB)

# 3. Ollama on localhost:11434
# - Default Ollama port
# - Can be configured for remote servers
```

### 2. File Upload Route

```python
@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Handle CSV file upload and preview
    
    Request: multipart/form-data with file
    Response: JSON with preview data
    """
    
    # 1. Validate file exists
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    # 2. Validate filename (security)
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400
    
    # 3. Validate file extension (case-insensitive)
    if not file.filename.lower().endswith('.csv'):
        return jsonify({'error': 'Only CSV files allowed'}), 400
    
    # 4. Save file securely
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    # 5. Read and preview CSV
    try:
        df = pd.read_csv(filepath)
        
        # Limit preview to first 5 rows (performance)
        preview = df.head(5).to_dict('records')
        
        return jsonify({
            'success': True,
            'filename': filename,
            'shape': df.shape,
            'columns': df.columns.tolist(),
            'preview': preview
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

**Security Considerations:**

```python
# Issue: Original code had case-sensitive check
if not file.filename.endswith('.csv'):  # WRONG: misses .CSV

# Solution: Case-insensitive check
if not file.filename.lower().endswith('.csv'):  # CORRECT

# Why it matters:
# - Windows: Users commonly upload .CSV (uppercase)
# - Security: Prevents .csv..exe attacks
```

### 3. LLM Code Generation Route

```python
@app.route('/generate', methods=['POST'])
def generate_code():
    """
    Generate EDA code using Ollama LLM
    
    Request: JSON with filename, analysis_type
    Response: JSON with generated code
    """
    
    data = request.get_json()
    filename = data.get('filename')
    analysis_type = data.get('analysis_type', 'basic')
    
    # 1. Load dataset
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    df = pd.read_csv(filepath)
    
    # 2. Create prompt for LLM
    prompt = f"""
You are a data scientist. Generate Python code for {analysis_type} EDA analysis.

Dataset: {filename}
Columns: {', '.join(df.columns)}
Shape: {df.shape}
Sample data:
{df.head(3).to_string()}

Generate concise, runnable Python code using pandas, numpy, and matplotlib.
Include:
- Data info and statistics
- Missing value analysis
- Distribution plots
- Correlation analysis

Code should be self-contained and ready to run.
"""
    
    # 3. Call Ollama LLM
    try:
        response = llm(prompt)
        generated_code = extract_code(response)
        
        return jsonify({
            'success': True,
            'code': generated_code
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

**LLM Prompt Engineering:**

```
Good prompt structure:
1. Role: "You are a data scientist"
   → Makes LLM behave consistently
   
2. Task: "Generate Python code for EDA"
   → Clear instruction
   
3. Context: Dataset info, columns, sample
   → LLM can tailor response
   
4. Requirements: What to include
   → Gets more complete code
   
5. Format: "Code should be self-contained"
   → Gets better output format
```

### 4. Code Extraction

```python
def extract_code(text):
    """
    Extract Python code from LLM response
    
    LLM returns: "Here's the code:\n```python\n...```"
    We need: Just the code block
    """
    
    # Find code block markers
    if '```python' in text:
        start = text.find('```python') + len('```python')
        end = text.find('```', start)
        return text[start:end].strip()
    elif '```' in text:
        start = text.find('```') + 3
        end = text.find('```', start)
        return text[start:end].strip()
    else:
        return text
```

### 5. Download Route

```python
@app.route('/download', methods=['POST'])
def download_code():
    """
    Send generated code as downloadable file
    
    Browser downloads as analysis_code.py
    """
    
    data = request.get_json()
    code = data.get('code')
    
    # Create temporary file
    temp_file = 'analysis_code.py'
    with open(temp_file, 'w') as f:
        f.write(code)
    
    # Send file to browser
    return send_file(
        temp_file,
        as_attachment=True,
        download_name='analysis_code.py'
    )
```

---

## Technology Choices & Tradeoffs

### Choice 1: Flask vs FastAPI vs Django

| Framework | Pros | Cons | Use Case |
|-----------|------|------|----------|
| **Flask** | Simple, flexible, good for learning | Less batteries included | MVP, prototypes (✓ OUR CHOICE) |
| **FastAPI** | Fast, async, modern | Complex for simple apps | High-performance APIs |
| **Django** | Complete framework, ORM, admin | Overkill, slow development | Large production apps |

**Decision:** Flask is right because:
- Project is simple (3 routes)
- Good for interviews (easy to explain)
- Fast prototype development
- Can scale up to FastAPI if needed

### Choice 2: Local LLM vs Cloud API

| Option | Pros | Cons | Use Case |
|--------|------|------|----------|
| **Ollama (Local)** | Privacy, free, offline | Slower, limited models | Development, privacy-critical (✓ OUR CHOICE) |
| **OpenAI API** | Fast, cutting-edge models | Cost, privacy concerns, rate limits | Production apps with budget |
| **Hugging Face API** | Free tier available | Rate limited, slower | Learning/development |

**Decision:** Ollama is right because:
- Free (no API keys/billing)
- Privacy (data stays local)
- Perfect for development/interviews
- Can easily swap to API later with LangChain

### Choice 3: CSV Upload Pattern

**Why CSV over Database?**
```
CSV (✓ our choice):
- Simple for users
- No setup required
- Works for one-off analysis
- Good for MVP

Database:
- Better for persistent data
- Multiple users
- Concurrent access
- Overkill for this project
```

---

## Interview Questions & Answers

### Q1: Walk me through the architecture

**Answer:**
```
"The app has three main components:

1. Flask backend that:
   - Serves HTML/CSS/JS frontend
   - Handles CSV file uploads
   - Calls the Ollama LLM to generate code
   - Serves generated code for download

2. Ollama (local LLM) that:
   - Runs on localhost:11434
   - Takes natural language prompts
   - Returns Python code based on the dataset

3. Frontend that:
   - Uploads CSV
   - Shows data preview
   - Requests code generation
   - Downloads the result

The data flow is:
User → Flask → Ollama → Flask → User

This architecture is simple, scalable, and good for MVP development."
```

### Q2: Why did you choose Flask and Ollama?

**Answer:**
```
"For Flask:
- Simple project (upload CSV, generate code, download)
- Flask is perfect for 3-4 routes
- Easy to explain in interviews
- Can scale up to FastAPI if needed
- Lighter than Django for this use case

For Ollama:
- Privacy: Data never leaves the machine
- Cost: Completely free (no API bills)
- Development: Can iterate without waiting for API responses
- Learning: Understand how LLM inference works locally

If this was production with millions of users,
I'd switch to FastAPI + OpenAI API.
Both are easy swaps because of LangChain abstraction."
```

### Q3: How does the code generation work?

**Answer:**
```
"The user uploads a CSV. We:

1. Read the CSV with pandas
2. Extract info: columns, shape, sample data
3. Create a prompt:
   'You are a data scientist. 
    Generate EDA Python code for this dataset: [info]'
4. Send prompt to Ollama LLM via LangChain
5. LLM returns code wrapped in ```python```
6. We extract the code block
7. Return to user for download

Key insight: The LLM doesn't see the actual data,
just metadata (columns, shape, sample rows).
This is faster and more privacy-preserving."
```

### Q4: What's the biggest limitation of your app?

**Answer:**
```
"Good question. Three limitations:

1. Large datasets: CSV read into memory.
   For >500MB files, would need streaming.
   Solution: Use Dask or database

2. LLM quality: Generated code is not perfect.
   Solution: Fine-tune Ollama on EDA code,
   or use GPT-4

3. Error handling: If LLM returns broken code,
   no validation.
   Solution: Add code linting before download
   (ast.parse, pylint)

Most critical is the LLM quality.
For v2, I'd:
- Add code validation
- Let users provide feedback
- Fine-tune on quality examples"
```

### Q5: How does Docker/deployment work?

**Answer:**
```
"We containerize with Docker to ensure:
- Same environment everywhere (laptop → cloud)
- Easy deployment to any platform
- Cloud Run can scale automatically

Dockerfile has three layers:

1. Base image: python:3.11-slim
   - Slim variant = smaller size

2. Install dependencies: pip install -r requirements.txt
   - Same packages as local dev

3. Run app: gunicorn app_flask.py
   - Production WSGI server (not Flask dev server)

Deployment:
$ gcloud run deploy app --source .
Google Cloud:
- Reads Dockerfile
- Builds image
- Deploys to Cloud Run
- Assigns HTTPS URL
- Auto-scales if traffic increases

Totally serverless - pay only for what you use."
```

### Q6: Security: What if someone uploads a huge file?

**Answer:**
```
"Good catch. We handle three security concerns:

1. File size limit:
   app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
   - Rejects files over 16MB
   - Prevents DOS attacks

2. Filename validation:
   secure_filename(file.filename)
   - Prevents directory traversal (../../../etc/passwd)
   - Removes dangerous characters

3. File type validation:
   if not file.filename.lower().endswith('.csv')
   - Rejects non-CSV files
   - Case-insensitive (catches .CSV too)

In production, I'd also:
- Scan uploads with antivirus
- Rate limit by IP (slow down attackers)
- Validate CSV structure
- Use signed URLs for downloads"
```

### Q7: How would you handle concurrent users?

**Answer:**
```
"Currently, app saves all uploads to same folder.
Issues:
- Filename collision: Two users upload same filename
- Privacy: One user's data visible to another

Better approach:

1. Use session/user IDs:
   uploads/user_id_12345/myfile.csv
   
2. Database for metadata:
   - user_id
   - filename
   - upload_timestamp
   - generated_code (cache)
   
3. Authentication:
   - Login required
   - Sessions to track user
   
4. Code caching:
   - Same CSV → same code
   - Set cache expiry (1 hour)

With these, could handle 1000+ concurrent users.
For massive scale (1M users), would need:
- Distributed file storage (S3)
- Microservices (separate LLM server)
- Load balancer
- Database replication"
```

---

## Key Takeaways for Interviews

### What Makes This Project Good

✅ **Solves a real problem:** Users want EDA analysis without coding  
✅ **Modern stack:** LangChain, Ollama, Docker, Cloud Run  
✅ **Good architecture:** Separated concerns, scalable  
✅ **Security conscious:** File validation, size limits  
✅ **Deployed:** Live on Google Cloud (not just local)  
✅ **Containerized:** Can run anywhere  

### What to Emphasize

1. **Technical depth:** Understand everything (Flask, LLMs, Docker, Cloud)
2. **Trade-offs:** Why Flask not FastAPI; why Ollama not GPT-4
3. **Security:** Input validation, file size limits, injection prevention
4. **Scalability:** How would you handle 1M users?
5. **Future improvements:** What would you do in v2?

### How to Explain It Quickly

**30-second version:**
"Flask app that takes CSV → generates EDA Python code using Ollama LLM → downloads code"

**2-minute version:**
"I built an AI data analyst. Users upload CSV files. The app reads the data, creates a prompt with column/sample info, sends it to Ollama LLM, extracts the generated Python code, and returns it for download. It's containerized with Docker and deployed to Google Cloud Run."

**5-minute version:**
[Explain architecture, show code samples, discuss trade-offs]

---

## Common Interview Follow-ups

### "Why not use pandas-profiling?"
```
"Great question! pandas-profiling is amazing for quick analysis.
But it doesn't generate custom Python code.

Our approach gives users:
1. Customizable analysis (users can modify code)
2. Learning opportunity (see how EDA is done)
3. Reproducible pipeline (run code later)

pandas-profiling is better for:
- Quick exploratory analysis
- Interactive reports
- When you don't need code export"
```

### "How do you handle model failures?"
```
"Currently basic error handling. I'd improve with:

1. LLM output validation:
   - Check if code is valid Python (ast.parse)
   - Run code in sandbox environment
   - Test with sample data

2. Graceful degradation:
   - If Ollama fails, show cached result
   - Queue requests if LLM overloaded

3. User feedback loop:
   - Let users rate generated code
   - Retrain on good examples

4. Monitoring:
   - Log all generations
   - Alert on high failure rate"
```

### "What's the hardest part you solved?"
```
"File upload and validation. Initially:

1. Case-sensitivity bug:
   Only checked .csv (lowercase).
   Windows users uploaded .CSV and it failed.
   
2. Code extraction:
   Ollama returns code in different formats:
   - ```python ... ```
   - ``` ... ```
   - No markers, just code in text
   
   Solution: Try multiple patterns to extract

3. LLM consistency:
   Some responses had explanations before code
   Others had code then explanation
   Others had broken syntax
   
   Solution: Add validation layer to test generated code"
```

---

## Final Interview Tips

### What Interviewers Want to See

1. **Can you explain your work?**
   - Use this guide to explain clearly
   - Know every line of code

2. **Did you think about edge cases?**
   - File validation, size limits
   - Error handling
   - Security issues

3. **Can you identify improvements?**
   - What would you do with more time?
   - What would you change?
   - How would you scale?

4. **Do you understand your stack?**
   - Why Flask?
   - How does Ollama work?
   - What's a Docker image?

5. **Did you learn from it?**
   - What did you learn about LLMs?
   - What would you do differently next time?

### Practice Your Story

Before interviews, practice explaining:
1. What the app does (30 seconds)
2. The architecture (2 minutes)
3. A code walkthrough (5 minutes)
4. Technical decisions and tradeoffs (3 minutes)

Total: 10-minute deep dive on your project.

This shows mastery and confidence. Interviewers love candidates
who know their own projects inside and out!

---

**Go crush those interviews! 🚀**
