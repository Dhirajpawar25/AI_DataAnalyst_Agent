# AI Data Analyst Agent

A production-grade web application that uses local LLMs (via Ollama) to automatically generate exploratory data analysis (EDA) code and provide statistical insights.

## 🎯 Features

- **Modern Web Interface** - Beautiful HTML/CSS/JavaScript frontend
- 📊 CSV file upload with drag-and-drop
- 🤖 AI-powered EDA code generation using local LLMs
- 🧠 Statistical insights and recommendations
- ⚠️ Comprehensive error handling
- 📝 Detailed logging and monitoring
- 🔒 Input validation and security checks
- 🎯 Production-ready configuration management
- 🚀 Deploy for free on Railway, Render, Google Cloud, or Oracle Cloud

## 🏗️ Architecture

### Frontend
- **HTML5** with semantic markup
- **CSS3** with modern design (flexbox, grid)
- **JavaScript** (Vanilla - no dependencies)
- Responsive design for mobile/desktop
- Drag-and-drop file upload

### Backend
- **Flask** - Python web framework
- **Gunicorn** - Production WSGI server
- **Ollama** - Local LLM inference
- **LangChain** - LLM orchestration
- **Pandas** - Data processing
- **Structured logging** - App monitoring

## 📋 Requirements

- Python 3.8+
- Ollama (local LLM inference)
- Mistral or compatible model
- 4GB+ RAM recommended

## 🚀 Quick Start

### 1. Setup

```bash
# Clone/download project
cd your-project-directory

# Create and activate virtual environment
python -m venv LLmPro
LLmPro\Scripts\activate  # Windows
source LLmPro/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### 2. Start Ollama

In a separate terminal:

```bash
# Pull model (if needed)
ollama pull mistral

# Start server
ollama serve
```

### 3. Run Application

```bash
python app_flask.py
```

Visit: http://localhost:5000

## 📦 Project Structure

```
.
├── app_flask.py          # Flask application
├── config.py             # Configuration management
├── logger.py             # Logging setup
├── data_processor.py     # Data utilities
├── llm_handler.py        # LLM interactions
├── file_handler.py       # File upload handling
├── test_app.py           # Unit tests
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   └── js/
│       └── app.js        # Client-side logic
├── uploads/              # Temporary file storage
├── Dockerfile            # Container configuration
├── docker-compose.yml    # Full stack setup
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── RUNNING.md           # How to run locally
├── DEPLOYMENT.md        # Free deployment options
└── SECURITY.md          # Security best practices
```

## 🌍 Free Deployment Options

### **Railway** (Recommended)
- Free tier: 5GB storage, 100GB bandwidth
- Easy GitHub integration
- Auto-deploys on push
- Suitable for small projects

[See DEPLOYMENT.md for full guide](DEPLOYMENT.md)

### **Google Cloud Run**
- 2M requests/month free
- Pay-per-use after free tier
- Serverless (no VM management)
- Good scalability

### **Oracle Cloud**
- Always free (truly no credit card renewal)
- 2 ARM instances free
- 100GB storage
- Best for long-term projects

### **Render**
- Free tier with limitations
- Similar to Heroku
- Easy to use
- Good for learning

## 🔒 Security Features

- ✅ File type & size validation
- ✅ CSV injection protection
- ✅ Input sanitization
- ✅ Environment-based configuration
- ✅ Secure session management
- ✅ HTTPS support
- ✅ Security headers
- ✅ Rate limiting ready
- ✅ Structured logging
- ✅ Error handling without exposure

See [SECURITY.md](SECURITY.md) for detailed security guide.

## 🐳 Docker Deployment

### Single Container

```bash
docker build -t ai-analyst .
docker run -p 5000:5000 ai-analyst
```

### Full Stack (App + Ollama)

```bash
docker-compose up
```

## 📊 Usage

1. **Upload CSV** - Drag or click to select
2. **Preview** - Review data structure and quality
3. **Generate** - Get AI-powered EDA code and insights
4. **Download** - Save the generated code

## 🛠️ Configuration

### Environment Variables

Create `.env` file:

```env
# Flask
FLASK_ENV=development
FLASK_SECRET_KEY=dev-key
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

### Configuration Options

See `config.py` for all available options.

## 📝 API Reference

### Upload File
```
POST /api/upload
Content-Type: multipart/form-data
```

### Generate Analysis
```
POST /api/generate-analysis
Content-Type: application/json
body: { "filepath": "..." }
```

### Health Check
```
GET /api/health
```

## 🧪 Testing

```bash
# Run tests
pytest test_app.py -v

# With coverage
pytest test_app.py --cov

# Security check
pip install bandit
bandit -r .
```

## 📊 Logs

Logs are written to `app.log`:

```bash
# View logs
tail -f app.log

# Search for errors
grep "ERROR" app.log
```

## 🚨 Troubleshooting

### Ollama Connection Error
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama
ollama serve
```

### Port Already in Use
```bash
# Find process on port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows
```

### File Upload Fails
```bash
# Ensure uploads folder exists
mkdir uploads
chmod 777 uploads  # macOS/Linux
```

## 📚 Documentation

- [RUNNING.md](RUNNING.md) - How to run locally
- [DEPLOYMENT.md](DEPLOYMENT.md) - Deployment options & guide
- [SECURITY.md](SECURITY.md) - Security hardening & best practices

## 🎨 Future Enhancements

- [ ] User authentication
- [ ] Save analysis history
- [ ] Multiple model support
- [ ] Advanced data visualization
- [ ] Real-time collaboration
- [ ] Custom model fine-tuning
- [ ] Budget tracking per user

## 🔗 Resources

- **Flask**: https://flask.palletsprojects.com
- **Ollama**: https://ollama.ai
- **LangChain**: https://langchain.com
- **Railway**: https://railway.app
- **OWASP**: https://owasp.org

## 📄 License

MIT License

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push branch (`git push origin feature/amazing`)
5. Open Pull Request

## 💬 Support

- Check logs: `app.log`
- Review docs: [RUNNING.md](RUNNING.md), [DEPLOYMENT.md](DEPLOYMENT.md)
- File issues with error details

---

**Made with ❤️ - Secure. Local. Fast.**
