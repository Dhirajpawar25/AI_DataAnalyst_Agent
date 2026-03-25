# DEPLOYMENT GUIDE

## 🚀 Free Deployment Options

### 1. **Railway (Recommended) - Most Beginner-Friendly**

**Cost:** Free tier: 5GB storage, 100GB bandwidth/month
**Hosting Ollama:** ❌ Not included (local only)

Steps:
1. Sign up: https://railway.app
2. Connect GitHub repository
3. Create `railway.json`:
```json
{
  "build": {
    "builder": "dockerfile"
  },
  "deploy": {
    "startCommand": "gunicorn -w 4 -b 0.0.0.0:$PORT app_flask:app",
    "healthcheckPath": "/api/health"
  }
}
```
4. Set environment variables in Railway dashboard
5. Deploy

---

### 2. **Heroku (Free Tier Discontinued in Nov 2022)**

⚠️ No longer offers free tier. Paid plans start at $7/month.

---

### 3. **Replit (Free - Best for Learning)**

**Cost:** Free tier included  
**Access:** https://replit.com

Steps:
1. Sign up and create new Repl
2. Select "Python" template
3. Upload your project files
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python app_flask.py`
6. Replit generates public URL automatically

**Limitations:**
- Can go to sleep after inactivity
- Limited computational resources
- May not be suitable for production

---

### 4. **PythonAnywhere (Free - Python-Specific)**

**Cost:** Free tier: 512MB disk, limited CPU  
**Access:** https://www.pythonanywhere.com

Steps:
1. Create free account
2. Upload files via web console
3. Create web app (Flask)
4. Configure WSGI file
5. Reload web app

**Limitations:**
- Limited to whitelisted external APIs
- Cannot run Ollama (no local models)

---

### 5. **Render (Free - Good Alternative)**

**Cost:** Free tier with some limitations  
**Access:** https://render.com

Steps:
1. Sign up at https://render.com
2. Connect GitHub or GitLab
3. Create new Web Service
4. Select Python environment
5. Build command: `pip install -r requirements.txt`
6. Start command: `gunicorn -w 4 -b 0.0.0.0:$PORT app_flask:app`
7. Deploy

---

### 6. **Google Cloud Run (Free Tier Generous)**

**Cost:** 2M requests/month free, then pay-per-use  
**Best for:** Serverless deployments

Requirements:
- Google Cloud account
- Docker container
- gcloud CLI

Steps:
```bash
# Install gcloud CLI
# Authenticate
gcloud auth login

# Deploy from Dockerfile
gcloud run deploy ai-data-analyst \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

---

### 7. **AWS Free Tier Options**

#### **EC2 Instance (Eligible first 12 months)**
- `t2.micro`: 1GB RAM, 1 vCPU free
- 30GB storage
- Limited but free for new accounts

#### **Lightsail** (Simplified EC2)
- Starting at $3.50/month
- Easy SSH access
- Good for small apps

---

### 8. **Oracle Cloud (Always Free)**

**Cost:** Truly always free (no credit card renewal)

Features:
- 2 `ARM A1 Compute` instances (3,000 OCPU hours/month)
- 4GB RAM per instance
- 100GB block storage
- Excellent for long-term free hosting

Steps:
1. Create free account at oracle.com/cloud/free
2. Launch compute instance (Ubuntu or others)
3. SSH into instance
4. Install dependencies and deploy

---

## 🔒 SECURITY BEST PRACTICES

### 1. **Environment Variables**

❌ Never commit secrets:
```bash
# .env file
FLASK_SECRET_KEY=your-secret-key-here
OLLAMA_API_KEY=...
```

```python
# Load from environment
import os
from dotenv import load_dotenv

load_dotenv()
secret_key = os.getenv('FLASK_SECRET_KEY')
```

### 2. **File Upload Security**

✅ Already implemented in `file_handler.py`:
```python
def validate_file(uploaded_file) -> Tuple[bool, str]:
    # Check file size
    if file_size_mb > config.MAX_FILE_SIZE_MB:
        return False, "File too large"
    
    # Check file type
    if not uploaded_file.name.endswith('.csv'):
        return False, "Invalid file type"
```

### 3. **CORS Protection**

```python
from flask_cors import CORS

# Whitelist allowed domains
CORS(app, resources={
    r"/api/*": {
        "origins": ["yourdomain.com", "www.yourdomain.com"]
    }
})
```

### 4. **Rate Limiting**

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/upload', methods=['POST'])
@limiter.limit("10 per hour")
def upload_file():
    ...
```

### 5. **HTTPS Enforcement**

```python
# Redirect HTTP to HTTPS
@app.before_request
def before_request():
    if not request.is_secure and os.getenv('ENV') == 'production':
        return redirect(
            request.url.replace('http://', 'https://', 1),
            code=301
        )
```

### 6. **Security Headers**

```python
@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response
```

### 7. **Input Validation**

✅ Already implemented:
- File size limits
- File type validation
- CSV parsing error handling
- Data validation

### 8. **Logging & Monitoring**

✅ Already implemented:
```python
# All operations logged to app.log
logger.info(f"Analysis completed for {filename}")
logger.error(f"Error: {str(e)}")
```

### 9. **API Authentication (Optional)**

For production with user accounts:

```python
from flask_httpauth import HTTPBearer

auth = HTTPBearer()

@app.route('/api/generate-analysis', methods=['POST'])
@auth.login_required
def generate_analysis(current_user):
    # Only authenticated users can generate analysis
    ...
```

### 10. **Database Security** (If Adding Database)

- Hash passwords with bcrypt
- Use parameterized queries
- Store sensitive data encrypted
- Regular backups

---

## 📋 DEPLOYMENT CHECKLIST

- [ ] Update `FLASK_SECRET_KEY` in production
- [ ] Set `FLASK_ENV=production`
- [ ] Enable HTTPS only
- [ ] Configure CORS for your domain
- [ ] Set up rate limiting
- [ ] Enable security headers
- [ ] Configure logging
- [ ] Set up monitoring/alerts
- [ ] Regular dependency updates
- [ ] Backup data regularly
- [ ] Test error handling
- [ ] Document deployment process

---

## 🎯 RECOMMENDED DEPLOYMENT STACK

### **Development** (Localhost)
```bash
python app_flask.py
```

### **Production (Railway/Render)**

1. **Dockerfile** (containerized app)
2. **Gunicorn** (production WSGI)
3. **Nginx** (reverse proxy)
4. **SSL/TLS** (HTTPS)

### **Docker Compose** (Local production testing)

```bash
docker-compose up
```

---

## 🐳 Docker Production Setup

Build and push to Docker Hub:

```bash
docker build -t yourusername/ai-analyst .
docker push yourusername/ai-analyst
```

Deploy to Railway/Render using Docker image

---

## 💚 Cost Comparison

| Platform | Free Tier | Best For |
|----------|-----------|----------|
| Railway | $5 credits | Small projects |
| Render | Limited (sleeps) | Learning |
| Google Cloud Run | 2M req/mo | Scalable |
| Oracle Cloud | Always free | Long-term |
| Replit | With limitations | Quick demos |
| PythonAnywhere | Limited | Python apps |

---

## 🔧 Environment Variables for Production

```env
# Flask
FLASK_ENV=production
FLASK_SECRET_KEY=<generate-with-secrets.token_urlsafe()>
FLASK_DEBUG=0

# LLM
LLM_MODEL=mistral
LLM_TIMEOUT=120

# Files
MAX_FILE_SIZE_MB=100
UPLOAD_FOLDER=/tmp/uploads

# Security
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax

# Logging
LOG_LEVEL=WARNING
```

---

## 📚 Resources

- Flask Documentation: https://flask.palletsprojects.com
- Railway Docs: https://docs.railway.app
- Google Cloud Run: https://cloud.google.com/run/docs
- OWASP Security: https://owasp.org/www-project-top-ten/
