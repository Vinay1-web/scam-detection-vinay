# Phish Hunter AI - Quick Index

Welcome to Phish Hunter AI! This file serves as your navigation hub for the entire project.

## 📚 Documentation Files

| Document | Purpose | For Whom |
|----------|---------|----------|
| [README.md](README.md) | Complete project overview & features | Everyone |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Step-by-step installation guide | Developers |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | Detailed API reference | Backend devs & integrators |
| [INDEX.md](INDEX.md) | This file - Quick navigation | Everyone |

## 🚀 Quick Start (5 Minutes)

### Option 1: Docker (Easiest)
```bash
docker-compose up --build
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
```

### Option 2: Local Development
```bash
# Terminal 1 - Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Terminal 2 - Frontend
cd frontend
npm install
npm run dev

# Open browser: http://localhost:3000
```

## 📁 Project Structure

```
SecureShield/
├── README.md                      # Main documentation
├── SETUP_GUIDE.md                # Installation guide
├── API_DOCUMENTATION.md          # API reference
├── INDEX.md                      # This file
├── docker-compose.yml            # Docker orchestration
├── .gitignore                    # Git ignore rules
│
├── frontend/                     # React/Next.js Frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx         # Main scanner page
│   │   │   └── dashboard/       # Admin dashboard
│   │   └── components/
│   │       ├── Stats.tsx        # Statistics component
│   │       └── Result.tsx       # Result display
│   ├── package.json
│   ├── tsconfig.json
│   ├── Dockerfile
│   └── .env.local              # Frontend env vars
│
├── backend/                      # FastAPI Backend
│   ├── main.py                  # API server entry point
│   ├── model.py                 # ML model & predictions
│   ├── url_utils.py             # URL analysis utilities
│   ├── config.py                # Configuration
│   ├── schemas.py               # Data models
│   ├── test_demo.py             # Demo script
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment template
│   ├── Dockerfile
│   └── models/                  # Saved models (if any)
│
└── ml_model/                     # Machine Learning
    ├── train_pipeline.py        # Model training script
    └── cognify/                 # Model storage
```

## 🔌 API Endpoints Summary

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Check API status |
| `/analyze` | POST | Analyze content (email/sms/url) |
| `/stats` | GET | Get scanning statistics |
| `/recent-threats` | GET | Get recent high-risk scans |
| `/docs` | GET | Interactive API docs (Swagger) |

**Full API docs:** See [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

## 💾 Environment Variables

### Backend (.env)
```
MONGODB_URI=mongodb://localhost:27017/
JWT_SECRET=your-secret-key
API_RATE_LIMIT=100
DEBUG=False
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📊 Main Features

✅ **Real-time Phishing Detection**
- Email content analysis
- SMS text scanning
- URL safety checking

✅ **AI-Powered Scoring**
- 0-100 risk scale
- Intelligent categorization
- Explainable results

✅ **Admin Dashboard**
- Real-time statistics
- Threat monitoring
- Trend analysis

✅ **Database Logging**
- Scan history
- Threat patterns
- Performance metrics

## 🧪 Testing

### Run Demo Script
```bash
cd backend
python test_demo.py
```

### Manual API Testing
```bash
# Test phishing email
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Click here to verify your bank account!",
    "type": "email"
  }'

# Get statistics
curl http://localhost:8000/stats

# Check health
curl http://localhost:8000/health
```

## 🌐 Accessing the Application

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:3000 | Main UI |
| Dashboard | http://localhost:3000/dashboard | Statistics |
| Backend API | http://localhost:8000 | REST API |
| API Docs | http://localhost:8000/docs | Swagger UI |
| API Docs (ReDoc) | http://localhost:8000/redoc | Alternative docs |
| MongoDB | mongodb://localhost:27017 | Database |

## 🔑 Key Features Explained

### Risk Scoring
```
0-30   (Low)    → Safe ✅
31-70  (Medium) → Caution ⚠️
71-100 (High)   → Danger ❌
```

### Detection Methods
1. **Keyword Analysis** - Detects urgent/phishing language
2. **URL Structure** - Checks for HTTPS, shorteners, suspicious domains
3. **Pattern Matching** - Identifies common phishing tactics
4. **Domain Reputation** - Validates sender domains

## 🛠️ Common Tasks

### Start Everything
```bash
docker-compose up --build
```

### Stop Everything
```bash
docker-compose down
```

### View Backend Logs
```bash
cd backend && python main.py
```

### View Frontend Logs
```bash
cd frontend && npm run dev
# Check browser console (F12)
```

### Restart MongoDB
```bash
# Assuming it's running locally
mongod --restart
```

### Clear Database
```bash
# WARNING: This deletes all data
mongo
use phish_hunter
db.dropDatabase()
```

## 📱 Using the Application

### 1. Main Scanner Page (http://localhost:3000)
1. Select content type (Email/SMS/URL)
2. Enter content to analyze
3. Click "Scan Now"
4. View results with risk score
5. Follow recommendations

### 2. Dashboard (http://localhost:3000/dashboard)
1. View total scans
2. Monitor risk levels
3. Track recent threats
4. Auto-refreshes every 5 seconds

## 🔒 Security Checklist

- [ ] Change JWT_SECRET in .env
- [ ] Enable HTTPS in production
- [ ] Whitelist CORS origins
- [ ] Set up rate limiting
- [ ] Enable MongoDB authentication
- [ ] Use strong database passwords
- [ ] Regular security audits
- [ ] Keep dependencies updated

## 📈 Performance Optimization

### Frontend
- Use Next.js Image optimization
- Enable CSS minification
- Implement lazy loading
- Use caching headers

### Backend
- Implement query caching
- Use connection pooling
- Enable gzip compression
- Optimize database indexes

### Database
- Create indexes on frequently queried fields
- Archive old scans
- Regular maintenance
- Monitor query performance

## 🚀 Deployment Checklist

- [ ] Set environment variables
- [ ] Build Docker images
- [ ] Test all endpoints
- [ ] Configure HTTPS certificates
- [ ] Set up DNS
- [ ] Configure load balancer
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Test disaster recovery

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature/name`
5. Submit pull request

## 📞 Support & Help

### Getting Help
- Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for setup issues
- Check [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API questions
- Review [README.md](README.md) for feature details
- Check JavaScript console for frontend errors
- Check terminal for backend errors

### Common Issues

**API not responding?**
- Ensure backend is running: `python main.py`
- Check port 8000 is available: `netstat -an | grep 8000`

**Frontend not loading?**
- Ensure frontend is running: `npm run dev`
- Check port 3000 is available
- Clear browser cache (Ctrl+Shift+Delete)

**Database connection error?**
- Ensure MongoDB is running
- Check connection string in .env
- Verify credentials

**Components not displaying?**
- Ensure npm dependencies installed: `npm install`
- Clear node_modules: `rm -rf node_modules && npm install`

## 📊 Project Statistics

- **Lines of Code:** ~2000+
- **Components:** 3 (Frontend)
- **API Endpoints:** 4 (Core)
- **AI Models:** 1 (Phishing detector)
- **Database Collections:** 2
- **Languages:** Python, TypeScript, JavaScript
- **Frameworks:** FastAPI, Next.js, React

## 📝 Version History

### v1.0.0 (Current)
- ✅ Basic phishing detection
- ✅ Email/SMS/URL analysis
- ✅ Real-time scoring
- ✅ Admin dashboard
- ✅ API endpoints
- ✅ Docker deployment

### Upcoming Features
- [ ] Browser extension
- [ ] Email plugin
- [ ] Advanced authentication
- [ ] Custom model training
- [ ] Mobile app
- [ ] Real-time alerts
- [ ] Threat intelligence API

## 📚 Learning Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com
- **Next.js Docs:** https://nextjs.org/docs
- **MongoDB Docs:** https://docs.mongodb.com
- **TensorFlow Docs:** https://tensorflow.org/docs
- **React Docs:** https://react.dev

## 💡 Tips & Tricks

### Speed Up Development
```bash
# Use hot reload
npm run dev  # Frontend auto-reloads
python -m uvicorn main:app --reload  # Backend auto-reloads
```

### Debug API
```bash
# Enable debug logging in config.py
DEBUG=True  # In .env

# Use Swagger UI at http://localhost:8000/docs
```

### Test API Quickly
```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"content":"Test","type":"email"}'
```

## 🎯 Next Steps

1. ✅ Set up environment (See SETUP_GUIDE.md)
2. ✅ Start servers (Backend + Frontend)
3. ✅ Test scanner interface
4. ✅ View dashboard
5. ✅ Run demo script (test_demo.py)
6. ✅ Explore API docs (/docs)
7. ✅ Read full documentation
8. ✅ Deploy to production

## 📞 Contact & Support

- **Issues:** GitHub Issues
- **Email:** support@phishhunterai.com
- **Documentation:** This project's docs folder

---

**Happy Phish Hunting! 🎣**

Last Updated: March 24, 2024
Version: 1.0.0
