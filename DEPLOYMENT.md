# Production Deployment Guide - Resume ATS Scorer

## Overview
This guide provides comprehensive instructions for deploying the Resume ATS Scorer API to production environments.

## Pre-Deployment Checklist

- [ ] All tests passing (`python test_api.py`)
- [ ] Dependencies listed in `requirements.txt`
- [ ] `.env.example` configured with production values
- [ ] Tesseract OCR installed on server
- [ ] Database backup created
- [ ] SSL certificates obtained
- [ ] API documentation reviewed
- [ ] Rate limiting configured
- [ ] Error logging setup
- [ ] Monitoring tools installed

## Deployment Options

### Option 1: Linux Server (Recommended for Production)

#### Prerequisites
```bash
sudo apt-get update
sudo apt-get install python3.9 python3-pip python3-venv
sudo apt-get install tesseract-ocr libtesseract-dev
sudo apt-get install gunicorn nginx
```

#### Setup Steps

1. **Clone project and setup environment:**
```bash
git clone <your-repo-url>
cd resume_ats_scorer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. **Configure environment:**
```bash
cp .env.example .env
# Edit .env with production values
nano .env
```

3. **Test locally:**
```bash
python test_api.py
python api.py  # Should run without errors
```

4. **Setup Gunicorn:**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api:app
```

5. **Configure Nginx (Reverse Proxy):**

Create `/etc/nginx/sites-available/resumeats`:

```nginx
upstream resumeats_api {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
}

server {
    listen 80;
    server_name api.resumeats.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.resumeats.com;

    # SSL Configuration
    ssl_certificate /etc/ssl/certs/api.resumeats.com.crt;
    ssl_certificate_key /etc/ssl/private/api.resumeats.com.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # Security Headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;

    # Logging
    access_log /var/log/nginx/resumeats_access.log;
    error_log /var/log/nginx/resumeats_error.log;

    # Proxy
    location /api/ {
        proxy_pass http://resumeats_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Timeouts for large file uploads
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
        proxy_read_timeout 300s;

        # Buffer settings
        proxy_buffering on;
        proxy_buffer_size 128k;
        proxy_buffers 256 16k;
    }

    # Static files
    location / {
        root /var/www/resumeats;
        try_files $uri /index.html;
    }
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/resumeats /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

6. **Setup Systemd Service:**

Create `/etc/systemd/system/resumeats.service`:

```ini
[Unit]
Description=Resume ATS Scorer API
After=network.target

[Service]
Type=notify
User=resumeats
WorkingDirectory=/opt/resumeats
Environment="PATH=/opt/resumeats/venv/bin"
ExecStart=/opt/resumeats/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 api:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable resumeats
sudo systemctl start resumeats
sudo systemctl status resumeats
```

### Option 2: Docker Deployment

#### Dockerfile
```dockerfile
FROM python:3.9-slim

# Install Tesseract
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create uploads directory
RUN mkdir -p uploads

# Expose port
EXPOSE 5000

# Run gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "api:app"]
```

#### Docker Compose
```yaml
version: '3.8'

services:
  resumeats-api:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - LOG_LEVEL=INFO
    volumes:
      - ./uploads:/app/uploads
      - ./logs:/app/logs
    restart: always
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/api/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./certs:/etc/ssl/certs:ro
    depends_on:
      - resumeats-api
    restart: always
```

### Option 3: Cloud Deployment (AWS/GCP/Azure)

#### AWS Lambda + API Gateway

1. **Package the application:**
```bash
pip install -r requirements.txt -t package/
cp -r . package/
zip -r lambda_function.zip package/
```

2. **Create Lambda function:**
- Runtime: Python 3.9
- Handler: api.handler
- Memory: 512MB+
- Timeout: 60s

3. **Create API Gateway:**
- Method: POST
- Integration: Lambda function
- CORS: Enabled

#### Google Cloud Run

```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/resumeats-api

# Deploy
gcloud run deploy resumeats-api \
  --image gcr.io/PROJECT_ID/resumeats-api \
  --platform managed \
  --region us-central1 \
  --memory 512Mi \
  --timeout 540s \
  --allow-unauthenticated
```

## Monitoring & Logging

### Application Logging

Update `utils/ats.py` to include logging:

```python
import logging

logger = logging.getLogger(__name__)

def calculate_detailed_score(resume_text, jd_text):
    logger.info(f"Calculating score for resume")
    # ... rest of function
    logger.info(f"Score calculated: {overall_score}")
```

### Monitor Setup (Prometheus)

```yaml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'resumeats-api'
    static_configs:
      - targets: ['localhost:5000']
```

## Security Hardening

### 1. API Rate Limiting
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["100 per minute"]
)

@app.route('/api/analyze')
@limiter.limit("50 per minute")
def analyze_resume():
    # ...
```

### 2. Authentication (JWT)
```python
from flask_jwt_extended import JWTManager, jwt_required

app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
jwt = JWTManager(app)

@app.route('/api/analyze', methods=['POST'])
@jwt_required()
def analyze_resume():
    # ...
```

### 3. Input Validation
```python
from marshmallow import Schema, fields, validate

class AnalyzeSchema(Schema):
    resume_text = fields.Str(required=True, validate=validate.Length(min=100))
    job_description = fields.Str(required=True, validate=validate.Length(min=50))
```

## Performance Optimization

### 1. Caching
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def find_technical_skills(resume_hash, jd_hash):
    # Cached results
```

### 2. Database Indexing (for stored results)
```sql
CREATE INDEX idx_resume_hash ON results(resume_hash);
CREATE INDEX idx_score ON results(overall_score);
```

### 3. Async Processing
```python
from celery import Celery

celery = Celery(app.name, broker='redis://localhost:6379')

@celery.task
def analyze_resume_async(resume_text, jd_text):
    # Long-running task
    return calculate_detailed_score(resume_text, jd_text)
```

## Backup & Recovery

### Database Backup
```bash
# Daily backup script
#!/bin/bash
BACKUP_DIR="/backups/resumeats"
DB_FILE="/data/resume_scores.db"
DATE=$(date +%Y%m%d_%H%M%S)

cp $DB_FILE $BACKUP_DIR/resume_scores_$DATE.db
tar czf $BACKUP_DIR/backup_$DATE.tar.gz /app

# Keep only last 30 days
find $BACKUP_DIR -type f -mtime +30 -delete
```

## Cost Optimization

- Use CDN for static assets
- Enable gzip compression in Nginx
- Use database connection pooling
- Implement request caching
- Monitor and optimize resource usage

## Rollback Procedure

```bash
# If deployment fails
git checkout <previous-commit>
pip install -r requirements.txt
python test_api.py
sudo systemctl restart resumeats
```

## Support & Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| High memory usage | Increase gunicorn workers timeout |
| PDF extraction fails | Check Tesseract installation |
| Slow API response | Enable caching, optimize DB queries |
| High error rate | Check logs: `tail -f /var/log/resumeats.log` |

### Resources

- Documentation: `README.md`
- API Docs: `/api/docs`
- Logs: `/var/log/resumeats/`
- Monitoring: Dashboard at `https://api.resumeats.com/admin`

## Contact

For production support: support@resumeats.com
