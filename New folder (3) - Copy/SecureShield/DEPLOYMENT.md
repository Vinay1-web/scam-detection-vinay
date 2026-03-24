# Deployment & Configuration Guide

## Pre-Deployment Checklist

### Security
- [ ] Update JWT_SECRET with strong random key
- [ ] Review CORS_ORIGINS whitelist
- [ ] Enable HTTPS in production
- [ ] Set DEBUG=False in production
- [ ] Review database credentials
- [ ] Enable MongoDB authentication
- [ ] Configure firewall rules
- [ ] Set up API rate limiting

### Functionality
- [ ] Test all API endpoints
- [ ] Verify database connectivity
- [ ] Check email/SMS/URL detection accuracy
- [ ] Test dashboard statistics
- [ ] Verify error handling
- [ ] Test with multiple browsers

### Performance
- [ ] Enable database indexes
- [ ] Configure caching
- [ ] Test load conditions
- [ ] Monitor memory usage
- [ ] Check response times
- [ ] Optimize images & assets

## Deployment Scenarios

## 1️⃣ Local Development Setup

### Requirements
- Python 3.10+
- Node.js 18+
- MongoDB 6.0+

### Setup Steps

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings
python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

**Access:**
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 2️⃣ Docker Compose Deployment

### Requirements
- Docker
- Docker Compose

### Setup Steps

```bash
# Clone and navigate
git clone <repo>
cd SecureShield

# Create .env file
cp backend/.env.example backend/.env
# Edit backend/.env as needed

# Build and start
docker-compose up --build

# Stop
docker-compose down

# View logs
docker-compose logs -f
```

**Services:**
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- MongoDB: mongodb://localhost:27017

---

## 3️⃣ Heroku Deployment (Backend)

### Requirements
- Heroku CLI
- Git

### Setup Steps

**1. Create Heroku app:**
```bash
heroku create phish-hunter-api
git remote -v
```

**2. Add MongoDB:**
```bash
# Use MongoDB Atlas
# Create account at mongodb.com/cloud/atlas
```

**3. Set environment variables:**
```bash
heroku config:set MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/phish_hunter
heroku config:set JWT_SECRET=your-secret-key
heroku config:set DEBUG=False
```

**4. Create Procfile:**
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

**5. Deploy:**
```bash
git push heroku main
```

**6. View logs:**
```bash
heroku logs --tail
```

**API URL:** https://phish-hunter-api.herokuapp.com

---

## 4️⃣ Vercel Deployment (Frontend)

### Requirements
- Vercel account
- GitHub account

### Setup Steps

**1. Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourname/phish-hunter.git
git push -u origin main
```

**2. Deploy Frontend on Vercel:**
- Visit vercel.com
- Import GitHub repository
- Select `frontend` directory
- Set environment variables:
  - `NEXT_PUBLIC_API_URL=https://phish-hunter-api.herokuapp.com`
- Deploy

**3. Custom Domain (Optional):**
- Add domain in Vercel settings
- Update DNS records

**Frontend URL:** https://your-app.vercel.app

---

## 5️⃣ AWS Deployment (EC2)

### Requirements
- AWS account
- EC2 instance (Ubuntu 22.04)
- RDS or MongoDB Atlas

### Setup Steps

**1. Launch EC2 Instance:**
```bash
# Security groups: Allow 80, 443, 8000, 3000

# SSH into instance
ssh -i your-key.pem ubuntu@your-instance-ip
```

**2. Install Dependencies:**
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3.11 python3-pip nodejs npm git -y

# Install MongoDB (optional, or use Atlas)
curl -fsSL https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
```

**3. Clone and Setup:**
```bash
git clone <repo>
cd SecureShield/backend

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env
```

**4. Install Nginx:**
```bash
sudo apt install nginx -y
sudo systemctl start nginx
```

**5. Create Nginx Config:**
```nginx
# /etc/nginx/sites-available/phish-hunter
upstream backend {
    server localhost:8000;
}

upstream frontend {
    server localhost:3000;
}

server {
    listen 80;
    server_name your-domain.com;

    location /api/ {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        proxy_pass http://frontend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**6. Enable and Start:**
```bash
sudo ln -s /etc/nginx/sites-available/phish-hunter /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

**7. Setup SSL (Let's Encrypt):**
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot certonly --nginx -d your-domain.com
```

**8. Start Services:**
```bash
# Backend
source /home/ubuntu/SecureShield/backend/venv/bin/activate
cd /home/ubuntu/SecureShield/backend
nohup python main.py > backend.log 2>&1 &

# Frontend
cd /home/ubuntu/SecureShield/frontend
npm install
nohup npm start > frontend.log 2>&1 &
```

---

## 6️⃣ Google Cloud Platform (GCP)

### Requirements
- GCP account
- gcloud CLI

### Setup Steps

**1. Create Cloud Run Service (Backend):**
```bash
gcloud run deploy phish-hunter-api \
  --source . \
  --platform managed \
  --region us-central1 \
  --set-env-vars MONGODB_URI=<your-mongodb-uri>
```

**2. Deploy Frontend on App Engine:**
```bash
gcloud app deploy
```

**3. Configure Custom Domain:**
```bash
gcloud domains register your-domain.com
```

---

## 7️⃣ DigitalOcean Deployment

### Requirements
- DigitalOcean account
- Droplet

### Setup Steps

**1. Create Droplet:**
- Choose Ubuntu 22.04
- Add SSH key
- Select 2GB RAM minimum

**2. Initial Setup:**
```bash
ssh root@your-droplet-ip

# Create non-root user
useradd -m -s /bin/bash appuser
usermod -aG sudo appuser
su - appuser

# Install dependencies (same as AWS)
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip nodejs npm -y
```

**3. Clone & Deploy:**
```bash
git clone <repo>
cd SecureShield
# Follow the same setup as AWS
```

**4. Setup Reverse Proxy with Nginx:**
```bash
# Same Nginx configuration as AWS step 5
```

---

## Production Configuration Examples

### .env (Production)
```env
# Database
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/phish_hunter

# Security
JWT_SECRET=<very-strong-random-key>
JWT_ALGORITHM=HS256
DEBUG=False

# API Configuration
API_RATE_LIMIT=100
MAX_TEXT_LENGTH=5000

# CORS - Only allow your frontend
CORS_ORIGINS=["https://your-domain.com"]

# Server
HOST=0.0.0.0
PORT=8000
```

### Docker Production

**docker-compose.prod.yml:**
```yaml
version: '3.8'

services:
  backend:
    image: phish-hunter-backend:prod
    environment:
      MONGODB_URI: ${MONGODB_URI}
      JWT_SECRET: ${JWT_SECRET}
      DEBUG: "False"
    ports:
      - "8000:8000"
    restart: always
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  frontend:
    image: phish-hunter-frontend:prod
    ports:
      - "3000:3000"
    restart: always
```

---

## Monitoring & Maintenance

### Health Checks

**Backend:**
```bash
curl https://your-api.com/health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

### Logging Setup

**Backend Logs:**
```bash
journalctl -u phish-hunter-backend -f
```

**Frontend Logs:**
```bash
# Check browser console (F12)
tail -f /var/log/nginx/error.log
```

**Database Monitoring:**
```bash
mongo
use phish_hunter
db.scans.countDocuments()
```

### Performance Monitoring

```python
# Add to main.py
from prometheus_client import Counter, Histogram
from prometheus_client import make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

REQUEST_COUNT = Counter('phish_hunter_requests', 'Total requests', ['method', 'endpoint'])
REQUEST_TIME = Histogram('phish_hunter_request_duration', 'Request duration')
```

### Backup Strategy

**Daily Backup:**
```bash
# MongoDB
mongodump --uri "mongodb+srv://user:pass@cluster.mongodb.net" --out ./backup_$(date +%Y%m%d)

# Upload to S3
aws s3 cp backup_* s3://your-bucket/ --recursive
```

---

## Scaling Checklist

- [ ] Add database replication
- [ ] Implement caching (Redis)
- [ ] Use CDN for static assets
- [ ] Load balancer for multiple instances
- [ ] Auto-scaling groups
- [ ] Database connection pooling
- [ ] Implement API rate limiting
- [ ] Monitor database performance

---

## Troubleshooting Deployment

| Issue | Solution |
|-------|----------|
| Port already in use | `lsof -i :8000` then kill process |
| Database connection error | Verify connection string & credentials |
| Module not found | Run `pip install -r requirements.txt` |
| npm dependencies error | Run `npm install --legacy-peer-deps` |
| CORS errors | Check CORS_ORIGINS in config |
| SSL certificate error | Renew with `certbot renew` |

---

## Cost Estimation (Monthly)

| Platform | Component | Estimated Cost |
|----------|-----------|-----------------|
| Heroku | Backend (hobby) | $7 |
| Vercel | Frontend (hobby) | Free |
| MongoDB Atlas | Database (free tier) | Free |
| Total | | ~$7/month |

**Scaling estimate:** $50-200/month at 10K daily users

---

## Security Hardening for Production

1. **Database Security:**
   - Enable MongoDB Atlas IP whitelist
   - Use strong passwords (16+ characters)
   - Enable encryption at rest & in transit

2. **API Security:**
   - Implement API key authentication
   - Enable rate limiting
   - Use HTTPS only
   - Set secure headers

3. **Infrastructure:**
   - Use VPN for sensitive operations
   - Enable security group restrictions
   - Regular security audits
   - Update dependencies regularly

4. **Monitoring:**
   - Set up alerts for errors
   - Monitor suspicious activity
   - Log all API calls
   - Regular backup verification

---

Last Updated: March 24, 2024
