# Phish Hunter AI - Quick Start Guide

## Prerequisites Checklist

- [ ] Python 3.10+
- [ ] Node.js 18+
- [ ] MongoDB (local or cloud)
- [ ] Git
- [ ] Terminal/Command Prompt

## Option 1: Local Development Setup (Recommended for Development)

### Step 1: Clone & Navigate
```bash
cd SecureShield
```

### Step 2: Backend Setup

**2a. Create Python environment:**
```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

**2b. Install dependencies:**
```bash
pip install -r requirements.txt
```

**2c. Setup environment file:**
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your settings
# Ensure MONGODB_URI points to your MongoDB instance
```

**2d. Start backend:**
```bash
# Make sure MongoDB is running first
# Then run:
python main.py

# Or use uvicorn directly:
uvicorn main:app --reload
```

✅ Backend running at: `http://localhost:8000`

### Step 3: Frontend Setup

**3a. Open new terminal, navigate to frontend:**
```bash
cd frontend
```

**3b. Install dependencies:**
```bash
npm install
```

**3c. Start development server:**
```bash
npm run dev
```

✅ Frontend running at: `http://localhost:3000`

### Step 4: Test the Application

1. Open browser: `http://localhost:3000`
2. Choose type (Email, SMS, or URL)
3. Enter test content
4. Click "Scan Now"
5. View results with risk score and recommendations
6. Go to `/dashboard` to see statistics

## Option 2: Docker Deployment (Production-Ready)

### Prerequisites
- Docker installed
- Docker Compose installed

### Quick Start

**1. Build and start all services:**
```bash
docker-compose up --build
```

**2. Services will be available at:**
- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- MongoDB: `mongodb://localhost:27017`

**3. Stop services:**
```bash
docker-compose down
```

### Environment Configuration
Create a `.env` file in the root directory:
```
JWT_SECRET=your-secure-secret-key-here
DEBUG=False
```

## Option 3: Cloud Deployment

### Using Vercel (Frontend)

1. Push code to GitHub
2. Go to vercel.com
3. Import your repository
4. Set environment variable: `NEXT_PUBLIC_API_URL=your-backend-url`
5. Deploy

### Using Heroku (Backend)

1. Create Heroku app
2. Add MongoDB Atlas URL
3. Deploy with Git
4. Update frontend API URL

## Testing the API

### Using cURL

**Test 1: Check Health**
```bash
curl http://localhost:8000/health
```

**Test 2: Scan Phishing Email**
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Urgent: Please verify your bank account immediately to avoid suspension!",
    "type": "email"
  }'
```

**Test 3: Check URL**
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "http://bit.ly/verify-now",
    "type": "url"
  }'
```

**Test 4: Get Statistics**
```bash
curl http://localhost:8000/stats
```

## Troubleshooting

### Backend won't start
- **Error:** `ModuleNotFoundError: No module named 'fastapi'`
  - Solution: Run `pip install -r requirements.txt` again

- **Error:** `MongoDB connection refused`
  - Solution: Start MongoDB service or check connection string in .env

### Frontend won't load
- **Error:** `Cannot find module 'next'`
  - Solution: Run `npm install` in frontend directory

- **Error:** API errors in console
  - Solution: Make sure backend is running on localhost:8000

### Database errors
- **Error:** `MongoServerError: not authorized`
  - Solution: Update MONGODB_URI with correct credentials in .env

## Performance Optimization

### Frontend
- Images are optimized with Next.js Image component
- CSS is minified with Tailwind
- Code splitting is automatic

### Backend
- Implement caching for repeated URLs
- Use connection pooling for MongoDB
- Add rate limiting for API calls

```python
# Rate limiting example
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/analyze")
@limiter.limit("100/minute")
async def analyze(request):
    # Your code here
    pass
```

## Security Hardening

### Before Production

1. **Update JWT Secret:**
   ```bash
   # Generate a strong secret
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

2. **Enable HTTPS:**
   - Use environment variable for secure cookies
   - Configure CORS origins properly

3. **Database Security:**
   - Use MongoDB Atlas with IP whitelisting
   - Enable authentication
   - Regular backups

4. **API Security:**
   - Implement rate limiting
   - Add request validation
   - Use API keys for production

5. **Frontend Security:**
   - Set Content Security Policy headers
   - Enable HTTPS only
   - Sanitize user inputs

## Environment Variables Reference

| Variable | Purpose | Example |
|----------|---------|---------|
| `MONGODB_URI` | Database connection | `mongodb://localhost:27017/` |
| `JWT_SECRET` | Token signing secret | `your-super-secret-key` |
| `API_RATE_LIMIT` | Requests per minute | `100` |
| `DEBUG` | Debug mode | `False` |
| `CORS_ORIGINS` | Allowed domains | `["http://localhost:3000"]` |

## Common Use Cases

### 1. Email Protection
User receives suspicious email → Pastes content → AI analyzes → Shows risk score → Provides action

### 2. Link Safety Check
User hovers/clicks link → Extracts URL → Checks domain reputation → Warns if suspicious

### 3. SMS Fraud Detection
User receives SMS → Enters text → Detects OTP scams → Alerts user

### 4. Admin Monitoring
Admin views dashboard → Sees threat trends → Identifies patterns → Updates model

## Next Steps

1. ✅ Set up local environment
2. ✅ Test with sample data
3. ✅ Deploy to server
4. ✅ Integrate with email clients (Chrome extension next)
5. ✅ Train custom model with your data

## Support Resources

- **API Docs:** `http://localhost:8000/docs` (Swagger UI)
- **Backend Logs:** Check terminal output
- **Frontend Logs:** Check browser console (F12)
- **Database:** Use MongoDB Compass for GUI management

## Quick Reference Commands

```bash
# Backend
cd backend && source venv/bin/activate
python main.py
pip install -r requirements.txt

# Frontend
cd frontend
npm install
npm run dev
npm run build

# Docker
docker-compose up --build
docker-compose down
docker-compose ps

# MongoDB
mongod  # Start server
mongo   # Start client
```

---

**Need help?** Check the README.md or create an issue on GitHub!
