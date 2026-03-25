# Google Cloud Deployment Checklist

✅ = Complete | ⬜ = To Do | ⚠️ = Attention Needed

## Pre-Deployment Checklist

### Local Setup
- [ ] Flask app runs locally: `python app_flask.py`
- [ ] Can upload CSV files locally
- [ ] Tests pass: `python test_application.py`
- [ ] No errors in `app.log`

### Required Files in Project Root
- [x] `app_flask.py` - Main Flask application
- [x] `requirements.txt` - Dependencies (includes gunicorn)
- [x] `Dockerfile` - Docker configuration (UPDATED ✓)
- [x] `.dockerignore` - Files to exclude (CREATED ✓)
- [x] `config.py` - Configuration
- [x] `logger.py` - Logging
- [x] `data_processor.py` - Data utilities
- [x] `llm_handler.py` - LLM integration
- [x] `file_handler.py` - File handling
- [x] `templates/` - HTML templates
- [x] `static/` - CSS and JavaScript

## Google Cloud Account Setup

- [ ] **Step 1**: Go to https://console.cloud.google.com/
- [ ] **Step 2**: Create new project named `ai-data-analyst`
- [ ] **Step 3**: Enable these APIs:
  - [ ] Cloud Run API
  - [ ] Cloud Build API
  - [ ] Container Registry API
- [ ] **Step 4**: Setup billing (free account with credit card verification)
- [ ] **Step 5**: Link billing to project

## gcloud CLI Setup

- [ ] **Install**: https://cloud.google.com/sdk/docs/install
- [ ] **Verify**: Run `gcloud --version`
- [ ] **Login**: Run `gcloud auth login`
- [ ] **Set Project**: Run `gcloud config set project ai-data-analyst`

## GitHub Setup (Optional but Recommended)

- [ ] Create GitHub repository
- [ ] Push your code: `git push origin main`
- [ ] (Cloud Build can auto-deploy from GitHub)

## Deployment Commands

### Quick Deploy (Recommended)
```powershell
# Navigate to project
cd "C:\Users\asus\100 days Data Science\LLms_Project"

# Deploy to Google Cloud Run
gcloud run deploy ai-data-analyst `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 512Mi `
  --timeout 60
```

**Expected output:**
```
✓ Building and pushing image
✓ Creating Revision  
✓ Routing traffic
Service URL: https://ai-data-analyst-abc123xyz.run.app
```

### After Deployment
- [ ] Copy Service URL
- [ ] Test in browser: `https://ai-data-analyst-xxx.run.app`
- [ ] Test API: `https://ai-data-analyst-xxx.run.app/api/health`
- [ ] Try uploading a CSV file

## Important Configuration

### Environment Variables (Optional)
For production, set these in your deployment:

```powershell
gcloud run deploy ai-data-analyst `
  --source . `
  --set-env-vars FLASK_ENV=production,LOG_LEVEL=INFO
```

### Port Configuration
- ⚠️ **IMPORTANT**: App must listen on port **8080** (not 5000)
- [ ] Dockerfile sets: `EXPOSE 8080`
- [ ] Flask runs on: `$PORT` (Cloud Run sets this)
- [ ] Gunicorn binds to: `:8080`

## Monitoring After Deployment

- [ ] **View Logs**: 
  ```powershell
  gcloud run logs read ai-data-analyst --limit=50
  ```

- [ ] **View Metrics**:
  ```powershell
  gcloud run services describe ai-data-analyst
  ```

- [ ] **Monitor Usage**:
  https://console.cloud.google.com/billing/reports

## Cost Verification

- [ ] Google Cloud free tier includes:
  - ✅ 2 million requests/month
  - ✅ All Cloud Run features
  - ✅ Automatic scaling
  - ✅ Managed security

- [ ] Expected cost for hobby project: **$0.00/month** ✓

## Troubleshooting

### If Deployment Fails

1. **Check Dockerfile validity**:
   ```powershell
   docker build -t test-image .
   ```

2. **Check for missing files**:
   ```powershell
   dir /b
   # Should show: app_flask.py, requirements.txt, Dockerfile, etc.
   ```

3. **View detailed logs**:
   ```powershell
   gcloud run deploy ai-data-analyst --source . --verbosity=debug
   ```

4. **Common errors**:
   - ❌ "Dockerfile not found" → Check filename spelling
   - ❌ "Port 8080 not exposed" → Update Dockerfile
   - ❌ "Module not found" → Add to requirements.txt
   - ❌ "Health check failing" → Check `/api/health` endpoint

### If App is Slow

- Cloud Run free tier has limited resources
- Upgrade if needed:
  ```powershell
  gcloud run deploy ai-data-analyst `
    --memory 1Gi `
    --cpu 2
  ```

## Update Deployment

To update your app after making code changes:

```powershell
# Just redeploy (same command as before)
gcloud run deploy ai-data-analyst --source .
```

Takes 2-5 minutes to update.

## Success Indicators ✅

After deployment, you should see:

1. ✅ Service URL in format: `https://ai-data-analyst-xxx.run.app`
2. ✅ Web interface loads in browser
3. ✅ Health endpoint returns: `{"status": "healthy"}`
4. ✅ Can upload CSV files
5. ✅ Data preview shows column information
6. ✅ No 500 errors in logs

## Next Steps After Deployment

1. **Share the URL** with others
2. **Monitor usage** in Cloud Console (free tier usage)
3. **Add authentication** if needed (optional)
4. **Setup custom domain** (optional, paid feature)
5. **Database integration** (optional, for storing results)

---

## Quick Reference

| Task | Command |
|------|---------|
| Deploy | `gcloud run deploy ai-data-analyst --source .` |
| View Logs | `gcloud run logs read ai-data-analyst --limit=50` |
| View Status | `gcloud run services describe ai-data-analyst` |
| Delete Service | `gcloud run services delete ai-data-analyst` |
| List Services | `gcloud run services list` |

---

## Important Notes

⚠️ **Ollama/LLM Issue**:
- Cloud Run is serverless (temporary containers)
- Can't run Ollama locally in container
- Solutions:
  1. Use OpenAI API (paid but $0.001 per 1000 tokens)
  2. Use Google Vertex AI (free tier available)
  3. Deploy to VM instead (Google Compute Engine free tier)

---

**You're ready to deploy! Follow the "Deployment Commands" section above.** 🚀

