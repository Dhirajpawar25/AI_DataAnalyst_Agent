FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Set environment variable for Python output
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for better layer caching)
COPY requirements.txt .

# Install Python dependencies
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

# Create uploads and logs directories with proper permissions
RUN mkdir -p uploads logs && chmod 777 uploads

# Expose port (Cloud Run assigns dynamically to 8080)
EXPOSE 8080

# Set environment variables for production
ENV FLASK_PORT=8080
ENV FLASK_ENV=production
ENV LOG_LEVEL=INFO

# Health check endpoint
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8080/api/health || exit 1

# Run app with gunicorn (Flask server)
CMD exec gunicorn --bind :8080 --workers 4 --worker-class sync --timeout 60 --access-logfile - --error-logfile - app_flask:app
