# RUNNING THE WEB APPLICATION

## Quick Start (Local Development)

### 1. Setup Python Environment

```bash
# Create virtual environment
python -m venv LLmPro

# Activate (Windows)
LLmPro\Scripts\activate

# Activate (macOS/Linux)
source LLmPro/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Ollama Service

In a separate terminal:

```bash
# Pull the model if needed
ollama pull mistral

# Start Ollama server
ollama serve
```

### 4. Run Flask Application

```bash
python app_flask.py
```

**Output:**
```
 * Serving Flask app 'app_flask'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### 5. Open in Browser

Navigate to: http://localhost:5000

---

## Automated Startup & Testing

### Quick Start (One Command)

**Windows PowerShell:**
```bash
powershell -ExecutionPolicy Bypass -File run.ps1 -Test
```

**Windows Command Prompt:**
```bash
run.bat
```

This will:
1. Activate the virtual environment
2. Check/start Flask application
3. Check Ollama status
4. Run automated tests

### Run Automated Tests Only

```bash
# Make sure Flask and Ollama are running, then:
python test_application.py
```

The test script will:
- ✓ Check if Flask is running
- ✓ Check if Ollama is running
- ✓ Test the health endpoint
- ✓ Upload a sample CSV file
- ✓ Validate data preview
- ✓ Generate AI analysis
- ✓ Display test results summary

### Interactive Startup Menu

```bash
# PowerShell (Windows)
powershell -ExecutionPolicy Bypass -File run.ps1

# Command Prompt (Windows)
run.bat
```

Menu options:
1. Run automated tests
2. Open application in browser
3. View Flask logs
4. Exit

---

## Usage

1. **Upload CSV** - Drag & drop or click to upload
2. **Preview Data** - Review columns, types, missing values
3. **Generate Analysis** - AI generates EDA code and insights
4. **Download** - Save the generated code

---

## Development vs Production

### Development Mode

```bash
# .env
FLASK_ENV=development
FLASK_DEBUG=1
LOG_LEVEL=DEBUG
```

```bash
python app_flask.py  # Auto-reload on changes
```

### Production Mode

```bash
# .env
FLASK_ENV=production
FLASK_DEBUG=0
LOG_LEVEL=WARNING
FLASK_SECRET_KEY=<secure-key>
```

Run with Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app_flask:app
```

---

## Docker Deployment

### Build Image

```bash
docker build -t ai-analyst .
```

### Run Container

```bash
docker run -p 5000:5000 \
  -e LLM_MODEL=mistral \
  -e FLASK_ENV=production \
  ai-analyst
```

### Docker Compose (Includes Ollama)

```bash
docker-compose up
```

Access at: http://localhost:8501

---

## Troubleshooting

### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill process
kill -9 <PID>  # macOS/Linux
taskkill /F /PID <PID>  # Windows
```

### Ollama Not Connecting

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If not, start Ollama in another terminal
ollama serve
```

### Module Import Errors

```bash
# Make sure virtual environment is activated
pip install -r requirements.txt --force-reinstall
```

### File Upload Fails

```bash
# Check permissions
chmod 777 uploads/  # macOS/Linux

# Clear upload folder
rm -rf uploads/*  # macOS/Linux
```

---

## Environment Variables

Create `.env` file:

```env
# Flask
FLASK_ENV=development
FLASK_SECRET_KEY=dev-secret-key
FLASK_PORT=5000

# LLM
LLM_MODEL=mistral
LLM_TIMEOUT=120

# Files
MAX_FILE_SIZE_MB=100

# Logging
LOG_LEVEL=INFO
LOG_FILE=app.log
```

---

## API Endpoints

### GET `/` 
Render main page

**Response:** HTML page

---

### POST `/api/upload`
Upload and preview CSV file

**Request:**
```
Content-Type: multipart/form-data
file: <CSV file>
```

**Response:**
```json
{
  "filename": "data.csv",
  "filepath": "/tmp/uploads/20240101_120000_data.csv",
  "shape": [1000, 10],
  "columns": ["id", "name", "age", ...],
  "dtypes": {"id": "int64", "name": "object", ...},
  "preview": [{...}, {...}],
  "missing_values": {"id": 0, "name": 2, ...},
  "schema_info": {...},
  "file_size_kb": 256.4
}
```

---

### POST `/api/generate-analysis`
Generate EDA code and insights

**Request:**
```json
{
  "filepath": "/tmp/uploads/20240101_120000_data.csv"
}
```

**Response:**
```json
{
  "code": "import pandas as pd\n...",
  "insights": "# Key Findings\n## Patterns\n..."
}
```

---

### GET `/api/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "llm_available": true
}
```

---

## Performance Tips

1. **Increase workers** for production:
   ```bash
   gunicorn -w 8 app_flask:app  # 8 workers
   ```

2. **Enable caching** for large datasets:
   ```python
   from flask_caching import Cache
   cache = Cache(app, config={'CACHE_TYPE': 'simple'})
   ```

3. **Process files asynchronously** for large uploads:
   ```python
   from celery import Celery
   # Add background task processing
   ```

4. **Add reverse proxy** (Nginx) for production:
   ```nginx
   upstream app {
       server 127.0.0.1:5000;
   }
   server {
       listen 80;
       location / {
           proxy_pass http://app;
       }
   }
   ```

---

## Monitoring

### Check Application Logs

```bash
# Real-time logs
tail -f app.log

# Last 50 lines
tail -50 app.log

# Search for errors
grep "ERROR" app.log
```

### System Monitoring

```bash
# CPU & Memory usage
top  # macOS/Linux
tasklist  # Windows

# Docker stats
docker stats
```

---

## Next Steps

See:
- [DEPLOYMENT.md](DEPLOYMENT.md) - Free hosting options
- [SECURITY.md](SECURITY.md) - Security hardening
- [README.md](README.md) - Full documentation
