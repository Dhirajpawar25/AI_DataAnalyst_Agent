# Google Cloud Deployment - Complete Free Tier Guide

## 📋 Overview

**Cost**: Completely FREE for the first 2 million requests/month
- Perfect for testing and small projects
- Automatic scaling (0 to infinity)
- Pay-per-use after free tier (negligible for hobby projects)

---

## ✅ Prerequisites Checklist

- [ ] Gmail account (or Google account)
- [ ] GitHub account with your code uploaded
- [ ] Credit card (for account verification only - NOT charged)
- [ ] gcloud CLI installed on your computer
- [ ] Docker installed (or use Cloud Shell)

---

## 🎯 Step-by-Step Deployment

### **Step 1: Create Google Cloud Project**

1. Go to https://console.cloud.google.com/
2. Click "Select a Project" at the top
3. Click "NEW PROJECT"
4. Enter project name: `ai-data-analyst`
5. Click "CREATE"
6. Wait 1-2 minutes for project to be created

---

### **Step 2: Enable Required APIs**

1. Go to: https://console.cloud.google.com/apis/dashboard
2. Click "ENABLE APIS AND SERVICES"
3. Search for and enable these APIs:
   - **Cloud Run API** (for running containers)
   - **Cloud Build API** (for building Docker images)
   - **Container Registry API** (for storing images)

✅ **Click "ENABLE" for each one**

---

### **Step 3: Setup Billing (Free)**

1. Go to: https://console.cloud.google.com/billing
2. Click "Create Account"
3. Fill in billing information (you WON'T be charged for free tier)
4. Verify with credit/debit card (one-time verification)
5. Link billing to your project

---

### **Step 4: Install gcloud CLI**

#### **Windows:**
```powershell
# Download from:
# https://cloud.google.com/sdk/docs/install-sdk

# Or use Chocolatey if you have it
choco install google-cloud-sdk

# After installation, restart your terminal
```

#### **Verify installation:**
```powershell
gcloud --version
```

---

### **Step 5: Prepare Your Project**

Ensure these files exist in your project:

```
c:\Users\asus\100 days Data Science\LLms_Project\
├── app_flask.py           ✅ Main app (MUST have this)
├── requirements.txt       ✅ Dependencies (MUST have this)
├── Dockerfile             ✅ Docker config (we'll create)
├── .dockerignore           ✅ Files to skip (we'll create)
├── templates/index.html   ✅ Web interface
├── static/css/style.css   ✅ Styling
└── static/js/app.js       ✅ JavaScript
```

---

### **Step 6: Create Dockerfile**

Create a file named `Dockerfile` (no extension) in your project root:

```dockerfile
# Use official Python runtime
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app_flask.py .
COPY config.py .
COPY logger.py .
COPY data_processor.py .
COPY llm_handler.py .
COPY file_handler.py .
COPY templates/ ./templates/
COPY static/ ./static/

# Create uploads directory
RUN mkdir -p uploads

# Expose port (Cloud Run assigns dynamically, but we set 8080)
EXPOSE 8080

# Set environment
ENV FLASK_PORT=8080
ENV FLASK_ENV=production

# Run app
CMD exec gunicorn --bind :8080 --workers 4 --timeout 60 app_flask:app
```

Save as `c:\Users\asus\100 days Data Science\LLms_Project\Dockerfile`

---

### **Step 7: Create .dockerignore**

Create a file named `.dockerignore` in your project root:

```
__pycache__
*.pyc
*.pyo
.env
.git
.gitignore
.pytest_cache
.venv
venv
LLmPro
uploads/*
*.log
.DS_Store
node_modules
```

Save as `c:\Users\asus\100 days Data Science\LLms_Project\.dockerignore`

---

### **Step 8: Update requirements.txt**

Ensure all dependencies are listed. Add if missing:

```txt
Flask==3.0.0
pandas>=2.2.0
numpy>=1.26.0
gunicorn==21.2.0
langchain==0.1.0
ollama==0.1.0
python-dotenv==1.0.0
werkzeug==3.0.1
requests>=2.31.0
```

---

### **Step 9: Authenticate with Google Cloud**

Open PowerShell and run:

```powershell
# Login to Google Cloud
gcloud auth login

# A browser window will open
# Select your Gmail account
# Click "Allow" to give gcloud permission
```

After authentication succeeds:

```powershell
# Set your project
gcloud config set project ai-data-analyst

# Verify
gcloud config list
```

---

### **Step 10: Deploy to Cloud Run**

Navigate to your project directory:

```powershell
cd "C:\Users\asus\100 days Data Science\LLms_Project"

# Deploy
gcloud run deploy ai-data-analyst `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 512Mi `
  --timeout 60 `
  --set-env-vars FLASK_ENV=production,LOG_LEVEL=INFO
```

**What this does:**
- `--source .` - Deploy from current directory
- `--platform managed` - Google manages infrastructure
- `--region us-central1` - Server location (US)
- `--allow-unauthenticated` - Allow public access (no API key needed)
- `--memory 512Mi` - 512MB RAM (free tier allows this)
- `--timeout 60` - Request timeout in seconds
- `--set-env-vars` - Environment variables

---

### **Step 11: Wait for Deployment**

The deployment takes **2-5 minutes**. You'll see:

```
Building using Dockerfile and skipping uploading Docker image.
...
✓ Building and pushing image
✓ Creating Revision
✓ Routing traffic
Service URL: https://ai-data-analyst-abc123xyz.run.app
```

**Copy the Service URL** - this is your deployment!

---

## 🌍 Access Your Application

Your app is now live at: **`https://ai-data-analyst-xxx.run.app`**

### Test it:
1. Open in browser: `https://ai-data-analyst-xxx.run.app`
2. You should see your web interface
3. Try uploading a CSV file
4. Check the health endpoint: `https://ai-data-analyst-xxx.run.app/api/health`

---

## ⚠️ Important Notes for Cloud Run

### **About Ollama/LLM**
❌ **Problem**: Ollama requires local GPU/CPU and can't run in serverless container
✅ **Solution**: Use one of these:

#### **Option A: Remove Ollama Dependency** (Recommended)
Replace Ollama with OpenAI API:
```python
# Instead of Ollama, use OpenAI
from openai import OpenAI

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}]
)
```

#### **Option B: Use Pre-built LLM API**
Use services like:
- Google Vertex AI (free tier available)
- Hugging Face Inference API
- Replicate API

#### **Option C: Keep Local Ollama**
Deploy to a VM instead of Cloud Run:
- Google Compute Engine (free tier: 1 f1-micro instance)
- Or use Oracle Cloud (always free)

---

## 🔄 Update Your Deployment

If you make changes to your code:

```powershell
# Redeploy (same command as before)
gcloud run deploy ai-data-analyst `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated
```

The deployment will be updated in 2-5 minutes.

---

## 💰 Monitor Costs (Free Tier)

1. Go to: https://console.cloud.google.com/billing/reports
2. Check your free tier usage
3. You get **2 million requests/month** free
4. After that, it's roughly **$0.40 per 1 million requests**

For a hobby project with 10,000 requests/day:
- **10,000 × 30 days = 300,000 requests/month** ✅ **FREE**

---

## 🚀 Advanced: Auto-Scaling Configuration

You can configure auto-scaling in `gcloud run deploy`:

```powershell
gcloud run deploy ai-data-analyst `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --min-instances 0 `
  --max-instances 100 `
  --concurrency 80
```

- `--min-instances 0` - Scales down to 0 when not used (saves costs)
- `--max-instances 100` - Can scale up to 100 instances if needed
- `--concurrency 80` - Handles 80 concurrent requests per instance

---

## 🔒 Security Best Practices for Cloud Run

### 1. **Use Environment Variables for Secrets**

```powershell
gcloud run deploy ai-data-analyst `
  --source . `
  --set-env-vars OPENAI_API_KEY=sk-xxxx,DATABASE_URL=...
```

Or use Google Secret Manager:

```powershell
# Create secret
echo "sk-xxxx" | gcloud secrets create openai-key --data-file=-

# Use in deployment
gcloud run deploy ai-data-analyst `
  --source . `
  --set-env-vars OPENAI_API_KEY=openai-key:latest
```

### 2. **Enable Cloud Run Security Features**

```powershell
# Set ingress (who can access)
gcloud run services update ai-data-analyst `
  --ingress internal  # Only from Google Cloud
  # or public (default)

# Require authentication
gcloud run deploy ai-data-analyst `
  --no-allow-unauthenticated
```

### 3. **Monitor Access Logs**

```powershell
# View logs
gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=ai-data-analyst" `
  --limit 50 `
  --format json
```

---

## 🆘 Troubleshooting

### **Deployment Fails**

```powershell
# Check build logs
gcloud run deploy ai-data-analyst --source . [--help for all options]

# View detailed errors
gcloud builds log <BUILD_ID> --stream
```

### **App Returns 500 Error**

1. Check logs:
```powershell
gcloud run logs read ai-data-analyst --limit=50
```

2. Common issues:
   - Missing environment variables
   - Port not set to 8080
   - Ollama not available (expected - use API instead)

### **App is Slow**

Cloud Run free tier has limited resources:
- 512MB RAM
- 1 CPU (shared)

Upgrade if needed:

```powershell
gcloud run deploy ai-data-analyst `
  --memory 1Gi `
  --cpu 2
```

---

## 📊 Monitoring Dashboard

1. Go to: https://console.cloud.google.com/run
2. Click your service name
3. View:
   - **Metrics**: CPU, memory, latency
   - **Logs**: Request/error logs
   - **Revisions**: Version history

---

## 🎯 Complete Command Reference

**Initial deployment:**
```powershell
gcloud run deploy ai-data-analyst `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 512Mi `
  --timeout 60
```

**Update with new code:**
```powershell
gcloud run deploy ai-data-analyst --source .
```

**View service details:**
```powershell
gcloud run services describe ai-data-analyst
```

**View logs:**
```powershell
gcloud run logs read ai-data-analyst --limit=50
```

**Delete service:**
```powershell
gcloud run services delete ai-data-analyst
```

---

## ✅ Verification Checklist

After deployment:

- [ ] Service URL accessible in browser
- [ ] Web interface loads
- [ ] Health endpoint returns `{"status": "healthy"}`
- [ ] Can upload CSV files
- [ ] Data preview works
- [ ] Logs show no errors
- [ ] Free tier usage under limits

---

## 🎓 Learning Resources

- **Google Cloud documentation**: https://cloud.google.com/run/docs
- **Cloud Run pricing**: https://cloud.google.com/run/pricing
- **gcloud CLI reference**: https://cloud.google.com/cli/docs/cheatsheet

---

## 📞 Support

**If deployment fails:**

1. Run deployment with verbose logging:
```powershell
gcloud run deploy ai-data-analyst `
  --source . `
  --verbosity debug
```

2. Check application logs:
```powershell
gcloud run logs read ai-data-analyst --limit=100
```

3. Common solutions:
   - Missing `Dockerfile`
   - Missing `requirements.txt`
   - Port not 8080
   - Missing environment variables

---

## 🏁 Summary

**Your application is deployed and live at:**
```
https://ai-data-analyst-[random-id].run.app
```

**Cost:** Completely FREE for the first 2 million requests/month ✅

**Time:** Takes about 5-10 minutes total

**Next Steps:**
1. Share the URL with others
2. Monitor usage in Cloud Console
3. Add authentication if needed
4. Upgrade resources only if necessary

