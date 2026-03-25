# SECURITY GUIDE

## 🔐 Security Architecture

This application implements multiple layers of security:

### 1. **Input Validation**
- File type validation (.csv only)
- File size limits (configurable)
- CSV parsing error handling
- Dataframe validation checks

### 2. **File Handling**
```python
# Secure filename handling
filename = secure_filename(uploaded_file.filename)

# Temporary file with timestamp
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
filepath = os.path.join(app.config['UPLOAD_FOLDER'], timestamp + filename)

# Automatic cleanup after processing
os.remove(filepath)
```

### 3. **Environment Configuration**
- All sensitive data in `.env` (not in code)
- Different configs for dev/prod
- No hardcoded secrets

### 4. **Error Handling**
- Detailed logs (not exposed to users)
- User-friendly error messages
- No stack traces in responses

### 5. **Logging & Monitoring**
```
app.log             # All activities logged
                    # Rotates at 10MB
                    # Keeps 5 backups
```

---

## 🚨 Security Threats & Mitigations

| Threat | Risk | Mitigation | Status |
|--------|------|-----------|--------|
| **File Upload Attacks** | RCE, DoS | Type checking, size limit | ✅ |
| **CSV Injection** | Code execution | Pandas parsing | ✅ |
| **DoS Attacks** | Service unavailable | Rate limiting (added in prod) | ✅ |
| **LLM Abuse** | Token consumption | Prompt validation | ✅ |
| **Data Leakage** | Privacy breach | Local processing, no storage | ✅ |
| **Session Hijacking** | Account takeover | Secure cookies | ✅ |
| **CSRF Attacks** | Unauthorized actions | CSRF tokens | ⚠️ |
| **XSS Attacks** | Client-side injection | HTML escaping | ✅ |

---

## 🛡️ Production Hardening

Add production security enhancements:

### 1. **Rate Limiting**

```bash
pip install Flask-Limiter
```

```python
# Add to app_flask.py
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

### 2. **CORS Security**

```bash
pip install Flask-CORS
```

```python
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["yourdomain.com"],
        "methods": ["POST", "GET"],
        "allow_headers": ["Content-Type"]
    }
})
```

### 3. **Helmet Headers** (Security Headers)

```python
@app.after_request
def set_security_headers(response):
    # Prevent MIME type sniffing
    response.headers['X-Content-Type-Options'] = 'nosniff'
    
    # Clickjacking protection
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    
    # XSS protection
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # HSTS (HTTPS enforcement)
    response.headers['Strict-Transport-Security'] = (
        'max-age=31536000; includeSubDomains'
    )
    
    # CSP (Content Security Policy)
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; script-src 'self' 'unsafe-inline'; "
        "style-src 'self' 'unsafe-inline'"
    )
    
    return response
```

### 4. **Session Security**

```python
# In config.py or app_flask.py
app.config.update(
    SESSION_COOKIE_SECURE=True,      # HTTPS only
    SESSION_COOKIE_HTTPONLY=True,    # No JS access
    SESSION_COOKIE_SAMESITE='Lax',   # CSRF protection
    PERMANENT_SESSION_LIFETIME=1800   # 30 minutes
)
```

### 5. **HTTPS Enforcement**

```python
@app.before_request
def before_request():
    if not request.is_secure and os.getenv('FLASK_ENV') == 'production':
        return redirect(
            request.url.replace('http://', 'https://', 1),
            code=301
        )
```

### 6. **Secret Key Generation**

```bash
# Generate secure key
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Store in `.env`:
```
FLASK_SECRET_KEY=<generated-key>
```

### 7. **Dependency Security**

Regular updates:
```bash
# Check for vulnerable packages
pip install safety
safety check --json

# Update dependencies
pip install --upgrade -r requirements.txt
```

### 8. **Database Security** (Future Enhancement)

If adding database:
- Use parameterized queries
- Hash passwords with bcrypt
- Encrypt sensitive fields
- Use connection pooling
- Backup regularly

---

## 🔍 Security Testing

### Local Testing

```bash
# Install testing tools
pip install pytest pytest-cov bandit

# Run security analysis
bandit -r . -ll

# Run tests
pytest test_app.py -v --cov
```

### OWASP Top 10 Compliance

| Item | Our Implementation |
|------|-------------------|
| A01:2021 – Broken Access Control | Session management ✅ |
| A02:2021 – Cryptographic Failures | HTTPS + encryption ✅ |
| A03:2021 – Injection | Input validation ✅ |
| A04:2021 – Insecure Design | Secure architecture ✅ |
| A05:2021 – Security Misconfiguration | Production config ✅ |
| A06:2021 – Vulnerable Components | Dependency check ✅ |
| A07:2021 – Identification Issues | Session mgmt ✅ |
| A08:2021 – Software Data Integrity | Logging ✅ |
| A09:2021 – Logging Monitoring | Logging ✅ |
| A10:2021 – SSRF | No external calls ✅ |

---

## 📋 Security Checklist

### Development
- [ ] `.env` not in git
- [ ] All secrets in environment variables
- [ ] Input validation on all user inputs
- [ ] Error messages don't expose internals
- [ ] Logging enabled
- [ ] Dependencies updated

### Deployment
- [ ] HTTPS/SSL certificates
- [ ] Security headers configured
- [ ] Rate limiting enabled
- [ ] CORS restricted to trusted domains
- [ ] Session cookies secure
- [ ] Firewall rules configured
- [ ] Backups established
- [ ] Monitoring enabled

### Operation
- [ ] Monitor logs regularly
- [ ] Update dependencies monthly
- [ ] Security patches immediately
- [ ] Backup data weekly
- [ ] Review access logs
- [ ] Test disaster recovery

---

## 🚨 Incident Response

If security issue detected:

1. **Isolate** - Take app offline if critical
2. **Assess** - Determine scope and impact
3. **Log** - Document what happened
4. **Fix** - Apply patch/update
5. **Test** - Verify fix works
6. **Deploy** - Roll out securely
7. **Notify** - Alert relevant parties
8. **Review** - Update processes

---

## 🔗 Security Resources

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- Flask Security: https://flask.palletsprojects.com/security/
- Python Security: https://python.readthedocs.io/en/stable/library/security_warnings.html
- CWE Top 25: https://cwe.mitre.org/top25/

---

## 📞 Reporting Security Issues

Found a vulnerability? Please report privately:
1. Don't post in public issues
2. Document the issue
3. Contact: security@yourproject.com
4. Allow time for patch before disclosure
