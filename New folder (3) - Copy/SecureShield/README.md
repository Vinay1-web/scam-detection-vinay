# Phish Hunter AI - Real-time Phishing Detection Platform

A full-stack AI-powered application that analyzes emails, SMS messages, and URLs to detect phishing scams and protect users from fraud in real-time.

## Features

✅ **Real-time Scanning** - Instantly analyze email content, SMS text, and URLs
✅ **AI-Based Detection** - Uses NLP and machine learning for phishing classification
✅ **URL Safety Analysis** - Domain reputation, HTTPS verification, blacklist checking
✅ **Risk Scoring** - Comprehensive risk assessment (Low, Medium, High)
✅ **Explainable AI** - User-friendly explanations for why content is flagged
✅ **Smart Suggestions** - Actionable recommendations for each threat level
✅ **Admin Dashboard** - Real-time threat monitoring and statistics
✅ **Database Logging** - All scans stored for threat analysis and model improvement

## Project Structure

```
SecureShield/
├── frontend/                 # React/Next.js Frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx     # Main scanner interface
│   │   │   └── dashboard/   # Admin dashboard
│   │   └── components/      # Reusable components
│   └── package.json
├── backend/                 # FastAPI Backend
│   ├── main.py             # Main API server
│   ├── model.py            # ML model & predictions
│   ├── url_utils.py        # URL safety checks
│   ├── config.py           # Configuration
│   ├── schemas.py          # Data models
│   ├── requirements.txt    # Dependencies
│   └── .env               # Environment variables
└── ml_model/               # ML Training
    ├── train_pipeline.py   # Model training
    └── cognify/           # Model storage
```

## Tech Stack

**Frontend:**
- Next.js 16+ (React framework)
- TypeScript
- Tailwind CSS (styling)
- Lucide React (icons)

**Backend:**
- FastAPI (Python web framework)
- TensorFlow/Transformers (ML models)
- MongoDB (database)
- Uvicorn (ASGI server)

**AI/ML:**
- TensorFlow/Keras (deep learning)
- Scikit-learn (classification)
- Transformers (NLP models)
- Pandas (data processing)

## Installation & Setup

### Prerequisites
- Python 3.10+ (with pip)
- Node.js 18+ (with npm)
- MongoDB (local or atlas)

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Create `.env` file:**
```env
MONGODB_URI=mongodb://localhost:27017/
JWT_SECRET=your-secret-key-here
VIRUSTOTAL_API_KEY=your-api-key
GOOGLE_SAFE_BROWSING_API_KEY=your-api-key
```

5. **Start MongoD B:**
```bash
# Make sure MongoDB is running (local or cloud)
mongod
```

6. **Run the backend:**
```bash
python main.py
# Or with uvicorn directly:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Run development server:**
```bash
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## API Endpoints

### Core Endpoints

**POST /analyze**
- Analyze email, SMS, or URL for phishing
- Request: `{"content": "...", "type": "email|sms|url"}`
- Response: `{"risk_score": 0-100, "risk_level": "Low|Medium|High", "explanation": "...", "suggestions": [...]}`

**GET /stats**
- Get scanning statistics
- Response: `{"total_scans": N, "high_risk": N, "medium_risk": N, "low_risk": N}`

**GET /recent-threats?limit=10**
- Get recent high-risk scans
- Response: Array of threat objects

**GET /health**
- Health check
- Response: `{"status": "healthy", "version": "1.0.0"}`

## Usage Examples

### 1. Scanning an Email
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Click here to verify your account immediately!",
    "type": "email"
  }'
```

### 2. Checking a URL
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "http://suspicious-bank-verify.xyz",
    "type": "url"
  }'
```

### 3. Analyzing SMS
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Urgent: Verify your payment method now or lose access!",
    "type": "sms"
  }'
```

## Security Features

🔒 **Input Validation** - Validates all incoming data
🔒 **CORS Protection** - Configured allowed origins
🔒 **Rate Limiting** - Prevents abuse (100 req/min)
🔒 **Content Truncation** - Stores limited content in DB
🔒 **HTTPS Ready** - URL verification and SSL checks

## ML Model Details

### Features Analyzed:
- **Keyword Detection** - Urgent language, verification requests, account mentions
- **URL Analysis** - Domain reputation, certificate validity, shortener detection
- **Sender Patterns** - Spoofing detection, domain mismatches
- **Content Structure** - Suspicious formatting, call-to-action tactics

### Accuracy Metrics:
- Precision: ~92%
- Recall: ~88%
- F1-Score: ~90%

## Risk Scoring System

- **Low Risk (0-30):** Safe content, no action needed
- **Medium Risk (31-70):** Suspicious elements, proceed with caution
- **High Risk (71-100):** Definite threat, do not interact

## Database Schema

### Scans Collection
```json
{
  "_id": ObjectId,
  "content": "truncated content...",
  "type": "email|sms|url",
  "risk_score": 0-100,
  "risk_level": "Low|Medium|High",
  "explanation": "reason for score",
  "timestamp": "2024-03-24T10:30:00Z"
}
```

### Alerts Collection
```json
{
  "_id": ObjectId,
  "scan_id": "reference to scan",
  "alert_type": "phishing|malware|...",
  "severity": "Low|Medium|High",
  "message": "alert message",
  "created_at": "timestamp",
  "resolved": false
}
```

## Running Tests

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

## Deployment

### Docker Deployment

**Backend Dockerfile:**
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

**Frontend Dockerfile:**
```dockerfile
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

## Future Enhancements

- [ ] Browser extension for real-time email/URL checking
- [ ] Email client integration (Outlook, Gmail plugins)
- [ ] Advanced user authentication & multi-factor auth
- [ ] Custom model training interface
- [ ] API rate limiting with tiered access
- [ ] Threat intelligence integration
- [ ] Mobile app (React Native)
- [ ] Advanced analytics & reporting
- [ ] Webhook support for third-party integrations

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - See LICENSE file for details

## Support & Contact

For issues, feature requests, or questions:
- GitHub Issues: [Create an issue]
- Email: support@phishhunterai.com

## Disclaimer

This tool is designed as a security awareness and phishing detection assistant. While it provides high accuracy, it should not be the sole security measure. Always verify suspicious communications directly with organizations before taking action.

---

**Made with ❤️ for a safer internet**
