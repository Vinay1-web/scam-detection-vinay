# Phish Hunter AI - Visual Architecture Guide

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE LAYER                                 │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │                     Next.js React Frontend                           │   │
│  │  ┌─────────────────────────────────────────────────────────────┐    │   │
│  │  │ Main Scanner (localhost:3000)                               │    │   │
│  │  │ • Email/SMS/URL input                                       │    │   │
│  │  │ • Real-time scanning                                        │    │   │
│  │  │ • Result display with risk score                           │    │   │
│  │  └─────────────────────────────────────────────────────────────┘    │   │
│  │  ┌─────────────────────────────────────────────────────────────┐    │   │
│  │  │ Admin Dashboard (localhost:3000/dashboard)                  │    │   │
│  │  │ • Statistics cards                                          │    │   │
│  │  │ • Recent threats table                                      │    │   │
│  │  │ • Auto-refresh every 5 seconds                             │    │   │
│  │  └─────────────────────────────────────────────────────────────┘    │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                        REST API (HTTP/HTTPS)
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                        API LAYER (FastAPI)                                  │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ FastAPI Server (localhost:8000)                                      │   │
│  │                                                                       │   │
│  │  POST /analyze          → Analyze content for phishing               │   │
│  │  GET  /stats            → Get scanning statistics                   │   │
│  │  GET  /recent-threats   → Get high-risk scans                       │   │
│  │  GET  /health           → API health check                          │   │
│  │  GET  /docs             → Interactive API documentation (Swagger)   │   │
│  │                                                                       │   │
│  │  Features:                                                           │   │
│  │  • Request validation (Pydantic)                                    │   │
│  │  • CORS middleware                                                   │   │
│  │  • Error handling                                                    │   │
│  │  • Rate limiting (100 req/min)                                      │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
                    │              │              │
                    ▼              ▼              ▼
        ┌───────────────────┐ ┌──────────┐ ┌──────────────────┐
        │   ML ENGINE       │ │   URL    │ │   DATABASE       │
        │  (model.py)       │ │ ANALYZER │ │   (MongoDB)      │
        ├───────────────────┤ │          │ ├──────────────────┤
        │ Phishing Detection│ │Domain    │ │Scans Collection  │
        │ • Keyword analysis│ │reputation│ │  • Content       │
        │ • Pattern match   │ │HTTPS     │ │  • Type          │
        │ • Risk scoring    │ │check     │ │  • Risk score    │
        │ • Explanation     │ │URL       │ │  • Risk level    │
        │                   │ │shortener │ │  • Timestamp     │
        │Risk Levels:       │ │detection │ │                  │
        │Low  (0-30)  ✅    │ │Blacklist │ │Alerts Collection │
        │Med  (31-70) ⚠️    │ │check     │ │  • Alert type    │
        │High (71-100)❌    │ │          │ │  • Severity      │
        │                   │ │Features: │ │  • Status        │
        │Detects:          │ │• Domain  │ │                  │
        │• Urgent lang     │ │  age     │ │Features:         │
        │• Verify requests │ │• HTTPS   │ │• Persistent      │
        │• Financial refs  │ │• Cert    │ │• Queryable       │
        │• Impersonation   │ │  validate│ │• Indexed         │
        │• Threat lang     │ │• Suspect│ │• Backed up       │
        │                   │ │  domains │ │                  │
        └───────────────────┘ └──────────┘ └──────────────────┘
```

## Data Flow Diagram

```
┌──────────────────┐
│  User Input      │
│  • Email         │
│  • SMS           │
│  • URL           │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Frontend        │
│  • Validation    │
│  • Type selection│
└────────┬─────────┘
         │ HTTP POST /analyze
         ▼
┌──────────────────┐
│  API Server      │
│  • Route handler │
│  • Input check   │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────────────┐
│  Processing Pipeline             │
│                                  │
│  1. Content Normalization        │
│     └─ Convert to lowercase      │
│     └─ Trim whitespace           │
│                                  │
│  2. Feature Extraction           │
│     └─ Detect keywords           │
│     └─ Check URL structure       │
│     └─ Analyze patterns          │
│                                  │
│  3. Risk Scoring                 │
│     └─ Keyword scoring +points   │
│     └─ URL analysis +points      │
│     └─ Pattern matching +points  │
│     └─ Cap score at 100          │
│                                  │
│  4. Risk Classification          │
│     └─ 0-30    → Low  ✅         │
│     └─ 31-70   → Med  ⚠️         │
│     └─ 71-100  → High ❌         │
│                                  │
│  5. Explanation Generation       │
│     └─ Identify reasons          │
│     └─ Build explanation string  │
│                                  │
│  6. Suggestion Generation        │
│     └─ Based on risk level       │
│     └─ Content type specific     │
│                                  │
└────────┬──────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│  Database Logging                │
│  • Insert scan record            │
│  • Update statistics             │
│  • Create alerts if high risk    │
└────────┬──────────────────────────┘
         │
         ▼
┌──────────────────┐
│  Response        │
│  • Risk score    │
│  • Risk level    │
│  • Explanation   │
│  • Suggestions   │
└────────┬─────────┘
         │ JSON Response
         ▼
┌──────────────────┐
│  Frontend        │
│  • Parse result  │
│  • Display score │
│  • Show color    │
│  • List warnings │
│  • Add options   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  User Sees:      │
│  • Risk bar      │
│  • Score %       │
│  • Explanation   │
│  • Actions to    │
│    take          │
└──────────────────┘
```

## Component Architecture

```
Frontend Structure
─────────────────
src/
├── app/
│   ├── page.tsx (Main Scanner)
│   └── dashboard/
│       └── page.tsx (Admin Dashboard)
└── components/
    ├── Result.tsx (Display Results)
    └── Stats.tsx (Display Statistics)

Backend Structure
─────────────────
backend/
├── main.py (API Server & Routes)
├── model.py (ML Logic)
├── url_utils.py (URL Analysis)
├── config.py (Configuration)
└── schemas.py (Data Models)
```

## Request/Response Flow

```
Request:
┌────────────────────────────────┐
│ POST /analyze                  │
│ Content-Type: application/json │
│                                │
│ {                              │
│   "content": "...",           │
│   "type": "email"|"sms"|"url" │
│ }                              │
└────────────────────────────────┘
           │
           ▼ Processing
        [Backend]
           │
           ▼
Response:
┌────────────────────────────────┐
│ 200 OK                         │
│ Content-Type: application/json │
│                                │
│ {                              │
│   "risk_score": 0-100,        │
│   "risk_level": "Low|Med|High",│
│   "explanation": "...",       │
│   "suggestions": [...]        │
│ }                              │
└────────────────────────────────┘
```

## Deployment Architecture

```
Development
───────────
User
 │
 ├─→ http://localhost:3000  (Frontend)
 │
 └─→ http://localhost:8000  (Backend)
      │
      └─→ MongoDB localhost:27017

Production (Docker)
──────────────────
    ┌──────────────────────────────┐
    │      Docker Network          │
    │  ┌────────────────────────┐   │
    │  │  Frontend (3000)       │   │
    │  │  Next.js Container     │   │
    │  └────────────────────────┘   │
    │  ┌────────────────────────┐   │
    │  │  Backend (8000)        │   │
    │  │  FastAPI Container     │   │
    │  └────────────────────────┘   │
    │  ┌────────────────────────┐   │
    │  │  MongoDB (27017)       │   │
    │  │  Database Container    │   │
    │  └────────────────────────┘   │
    └──────────────────────────────┘

Production (Cloud)
──────────────────
    ┌─────────────────────────────┐
    │  User Browser               │
    └────────────┬────────────────┘
                 │ HTTPS
    ┌────────────▼────────────────┐
    │  Load Balancer / Nginx       │
    └────────────┬────────────────┘
                 │
         ┌───────┴────────┐
         │                │
    ┌────▼──────┐  ┌─────▼────┐
    │ Frontend   │  │ Backend   │
    │ (Vercel)   │  │ (Heroku)  │
    └────┬───────┘  └────┬──────┘
         │                │
         └────────┬───────┘
                  │
         ┌────────▼──────────┐
         │ MongoDB Atlas      │
         │ (Cloud Database)   │
         └───────────────────┘
```

## ML Model Pipeline

```
Input Text
    │
    ▼
┌─────────────────────────────────┐
│ Text Preprocessing              │
│ • Lowercase                     │
│ • Remove whitespace             │
│ • Split into tokens             │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ Feature Extraction              │
│                                 │
│ Keyword Features:               │
│ • Urgent words (3 types)       │
│ • Action words (verify, etc)   │
│ • Financial words (bank, etc)  │
│ • Threat words (suspend, etc)  │
│                                 │
│ Pattern Features:               │
│ • URL structure                │
│ • Domain reputation            │
│ • Certificate validity         │
│ • Special characters           │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ Scoring Engine                  │
│                                 │
│ For each feature:               │
│ IF detected THEN +points        │
│                                 │
│ Max score = 100                 │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ Classification                  │
│                                 │
│  score < 30  → LOW  ✅          │
│  30 ≤ score < 70 → MEDIUM ⚠️   │
│  score ≥ 70  → HIGH ❌          │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ Explanation Generation          │
│                                 │
│ Build string from detected      │
│ features and patterns           │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│ Suggestion Generation           │
│                                 │
│ Based on risk_level:            │
│ • High: "Do not interact"       │
│ • Medium: "Verify carefully"    │
│ • Low: "No action needed"       │
└────────────┬────────────────────┘
             │
             ▼
Result Object
{
  risk_score: int,
  risk_level: str,
  explanation: str,
  suggestions: list
}
```

## Technology Stack Visualization

```
FRONTEND LAYER
┌─────────────────────────────────┐
│  React 18+                       │
│  ├─ Next.js 16+                 │
│  ├─ TypeScript                  │
│  ├─ Tailwind CSS                │
│  └─ Lucide React Icons          │
└─────────────────────────────────┘
              │
        REST API (JSON)
              │
BACKEND LAYER
┌─────────────────────────────────┐
│  Python 3.10+                   │
│  ├─ FastAPI                     │
│  ├─ Uvicorn                     │
│  ├─ Pydantic                    │
│  ├─ Scikit-learn                │
│  └─ PyMongo                     │
└─────────────────────────────────┘
              │
        MongoDB Protocol
              │
DATA LAYER
┌─────────────────────────────────┐
│  MongoDB 6.0+                   │
│  ├─ Scans Collection            │
│  ├─ Alerts Collection           │
│  └─ Users Collection (future)   │
└─────────────────────────────────┘
```

## Security Flow

```
User Request
    │
    ▼
┌──────────────────────┐
│ HTTPS Encryption     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ CORS Validation      │
│ (Only allowed origins)
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Input Validation     │
│ (Pydantic models)    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Rate Limiting        │
│ (100 req/min)        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Processing           │
│ (Safe operations)    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Database Access      │
│ (Secure connection)  │
└──────────┬───────────┘
           │
           ▼
Response (Logged)
```

## Performance Optimization Layers

```
Frontend Optimization
─────────────────────
• Next.js Image optimization
• JavaScript code splitting
• CSS minification (Tailwind)
• Lazy loading components
• Browser caching

Backend Optimization
────────────────────
• Connection pooling (MongoDB)
• Request caching
• Response compression
• Index optimization
• Query optimization

Database Optimization
─────────────────────
• Indexed fields
• Proper data types
• Connection pooling
• Regular maintenance
• Archive old data
```

---

**Understanding this architecture will help with development, debugging, and deployment!**

Last Updated: March 24, 2024
