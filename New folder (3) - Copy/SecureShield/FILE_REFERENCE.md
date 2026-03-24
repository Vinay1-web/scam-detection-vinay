# Phish Hunter AI - File Reference & Quick Start

## 📋 Complete File Inventory

### 📖 Documentation Files

| File | Purpose | Size | Type |
|------|---------|------|------|
| README.md | Project overview, features, architecture | Large | Core |
| SETUP_GUIDE.md | Installation & configuration instructions | Large | Essential |
| API_DOCUMENTATION.md | API endpoints, schemas, examples | Large | Reference |
| DEPLOYMENT.md | Deployment guides for various platforms | Large | Production |
| INDEX.md | Navigation hub & quick reference | Large | Navigation |
| FILE_REFERENCE.md | This file - Complete file inventory | Medium | Reference |

### 🎨 Frontend Files

| File | Purpose | Framework |
|------|---------|-----------|
| frontend/src/app/page.tsx | Main scanner interface | Next.js/React |
| frontend/src/app/dashboard/page.tsx | Admin dashboard | Next.js/React |
| frontend/src/components/Result.tsx | Risk result display component | React |
| frontend/src/components/Stats.tsx | Statistics cards component | React |
| frontend/package.json | Frontend dependencies | npm |
| frontend/tsconfig.json | TypeScript configuration | TS |
| frontend/tailwind.config.js | Tailwind styling config | CSS |
| frontend/Dockerfile | Frontend container image | Docker |

### 🔧 Backend Files

| File | Purpose | Language |
|------|---------|----------|
| backend/main.py | FastAPI server & endpoints | Python |
| backend/model.py | ML model & phishing detection | Python |
| backend/url_utils.py | URL analysis & domain checks | Python |
| backend/config.py | Configuration & environment vars | Python |
| backend/schemas.py | Pydantic data models | Python |
| backend/test_demo.py | Demo script & testing | Python |
| backend/requirements.txt | Python dependencies | pip |
| backend/.env.example | Environment variables template | Config |
| backend/Dockerfile | Backend container image | Docker |

### 🐳 Deployment Files

| File | Purpose | Type |
|------|---------|------|
| docker-compose.yml | Multi-container orchestration | Docker |
| .gitignore | Git exclusion rules | Config |

### 📊 ML/Data Files

| File | Purpose | Type |
|------|---------|------|
| ml_model/train_pipeline.py | Model training script | Python |
| ml_model/cognify | Model storage directory | Folder |

---

## 🚀 Quick Start Commands

### Local Development (Fastest)

```bash
# Terminal 1: Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py

# Terminal 2: Frontend
cd frontend
npm install
npm run dev

# Open browser: http://localhost:3000
```

### Docker (One Command)

```bash
docker-compose up --build
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
```

---

## 🎯 Key Files Explained

### Frontend Entry Point: `page.tsx`
- Main scanner interface
- Input for Email/SMS/URL
- "Scan Now" button
- Real-time result display

### Backend Entry Point: `main.py`
- FastAPI server
- REST API endpoints
- MongoDB integration
- CORS & error handling

### ML Engine: `model.py`
- Phishing detection algorithm
- Risk scoring (0-100)
- Explanation generation
- Pattern matching

### Configuration: `config.py`
- Database settings
- JWT configuration
- API rate limits
- CORS origins

---

## 📊 Project Statistics

```
Total Files: ~20+
Total Lines of Code: ~3000+
Total Documentation: ~2000+ lines

Languages:
  - Python (Backend): ~800 lines
  - TypeScript (Frontend): ~400 lines
  - Markdown (Docs): ~2000 lines
  - Configuration: ~300 lines

Size:
  - Backend: ~2 MB (without dependencies)
  - Frontend: ~500 KB (without dependencies)
  - Total with node_modules: ~500 MB
  - Total with venv: ~200 MB
```

---

## 🔄 File Dependencies

```
Frontend
├── React/Next.js
├── Tailwind CSS
├── Lucide React (icons)
└── TypeScript

Backend
├── FastAPI
├── Uvicorn
├── MongoDB
├── Pydantic
└── Python 3.10+

Database
└── MongoDB

Deployment
├── Docker
├── Docker Compose
└── Nginx (production)
```

---

## 📱 Accessing Features

### Main Scanner (http://localhost:3000)
- File: `frontend/src/app/page.tsx`
- Features: Email/SMS/URL scanning

### Admin Dashboard (http://localhost:3000/dashboard)
- File: `frontend/src/app/dashboard/page.tsx`
- Features: Statistics, threat monitoring

### API Documentation (http://localhost:8000/docs)
- Generated from: `backend/main.py`
- Format: Swagger OpenAPI

---

## 🔑 Essential Configuration Files

### Backend Environment
- File: `backend/.env`
- Required vars: MONGODB_URI, JWT_SECRET
- Template: `backend/.env.example`

### Frontend Environment
- File: `frontend/.env.local` (optional)
- Uses: NEXT_PUBLIC_API_URL

---

## 🧪 Testing & Demo

### Run Demo
```bash
cd backend
python test_demo.py
```

### Manual Testing
```bash
# Health check
curl http://localhost:8000/health

# Analyze content
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"content":"test","type":"email"}'

# Get stats
curl http://localhost:8000/stats
```

---

## 📦 Dependencies Summary

### Python (Backend)
- fastapi (web framework)
- uvicorn (ASGI server)
- pymongo (database)
- pydantic (validation)
- pandas (data processing)
- scikit-learn (ML toolkit)
- python-dotenv (environment)
- slowapi (rate limiting)

### Node.js (Frontend)
- next (React framework)
- react (UI library)
- typescript (type safety)
- tailwindcss (styling)
- lucide-react (icons)
- eslint (code quality)

---

## 🌐 Environment Variables Reference

| Variable | Location | Default | Purpose |
|----------|----------|---------|---------|
| MONGODB_URI | backend/.env | localhost:27017 | Database |
| JWT_SECRET | backend/.env | required | Token signing |
| API_RATE_LIMIT | backend/.env | 100 | Requests/minute |
| DEBUG | backend/.env | False | Debug mode |
| NEXT_PUBLIC_API_URL | frontend/.env.local | http://localhost:8000 | API base URL |

---

## 🔒 Security Files

- `.env` files (NOT in git)
- `.env.example` (template only)
- `.gitignore` (excludes sensitive files)
- Dockerfile (production builds)

---

## 📈 Scalability Considerations

| Component | Current | Scalable To |
|-----------|---------|------------|
| Requests/sec | 10-50 | 1000+ (with optimization) |
| Users | 50-100 | 10,000+ (with load balancing) |
| Database size | MB | GB (with sharding) |
| Response time | 100-300ms | <100ms (with caching) |

---

## 🛠️ Development Workflow

1. **Make changes** to source files
2. **Hot reload** (auto-refresh in dev mode)
3. **Test locally** with demo script
4. **Create .env** with your config
5. **Run test suite** (pytest for backend)
6. **Deploy** using Docker or manual process

---

## 📚 Documentation Map

```
README.md ─────────────────────── Overview & Features
    ├── SETUP_GUIDE.md ────────── Installation Guide
    ├── API_DOCUMENTATION.md ──── API Reference
    ├── DEPLOYMENT.md ──────────── Deployment Guide
    ├── INDEX.md ───────────────── Navigation Hub
    └── FILE_REFERENCE.md ─────── This File
```

---

## 🎓 Learning Path

### For Beginners
1. Read README.md
2. Follow SETUP_GUIDE.md
3. Run the application locally
4. Test with demo script
5. Explore the UI

### For Developers
1. Read API_DOCUMENTATION.md
2. Study backend/main.py
3. Understand model.py
4. Review frontend/page.tsx
5. Modify and extend

### For DevOps/Deployment
1. Study DEPLOYMENT.md
2. Review docker-compose.yml
3. Test Docker setup
4. Configure for your platform
5. Deploy and monitor

---

## 🚨 Common Issues & Solutions

| Issue | Check File | Solution |
|-------|-----------|----------|
| API won't start | backend/main.py | Check Python 3.10+ installed |
| Frontend won't load | frontend/page.tsx | Run `npm install` |
| Database error | backend/config.py | Check MONGODB_URI in .env |
| CORS error | backend/main.py | Verify CORS_ORIGINS setting |
| Port in use | Any | Kill process using port |

---

## 💾 Backup Important Files

These files should be backed up regularly:
- `backend/.env` (database credentials)
- MongoDB data (nightly backups)
- Frontend build artifacts
- Database snapshots

---

## 📞 File Modification Guidelines

### Do NOT Edit
- `package.json` versions (unless intentional)
- `requirements.txt` versions (unless needed)
- `.gitignore` (unless adding patterns)

### Safe to Edit
- `.env` files (not in git)
- Configuration values
- API endpoints
- React components

### Requires Restart
- Python code (backend)
- Environment variables (.env)
- Docker images

---

## 🔍 File Organization Logic

```
SecureShield/
├── Docs (for users & developers)
├── Backend (Python API)
├── Frontend (React UI)
├── ML (Training scripts)
└── Config (Docker, env templates)
```

---

## 📊 File Usage Frequency

**Daily:**
- page.tsx
- main.py
- .env

**Weekly:**
- dashboard/page.tsx
- model.py
- API_DOCUMENTATION.md

**Installation:**
- requirements.txt
- package.json
- SETUP_GUIDE.md

**Deployment:**
- docker-compose.yml
- DEPLOYMENT.md
- Dockerfile

---

## 🎯 Next Actions

1. ✅ Review this file for understanding
2. ✅ Open README.md for overview
3. ✅ Follow SETUP_GUIDE.md to install
4. ✅ Start backend & frontend
5. ✅ Test scanner at localhost:3000
6. ✅ Check API docs at localhost:8000/docs
7. ✅ Run demo.py for testing

---

**Happy Development! 🚀**

For detailed information, see the main documentation files.
Last Updated: March 24, 2024
