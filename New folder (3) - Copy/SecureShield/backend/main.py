from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from pymongo import MongoClient
from model import predict_phishing, explain_phishing
from url_utils import check_url_safety, check_domain_reputation, extract_urls_from_email
from config import CORS_ORIGINS, MONGODB_URI, DB_NAME
import os

app = FastAPI(title="Phish Hunter AI API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
try:
    client = MongoClient(MONGODB_URI)
    db = client[DB_NAME]
    scans_collection = db.scans
    alerts_collection = db.alerts
    print("Connected to MongoDB successfully")
except Exception as e:
    print(f"MongoDB connection error: {e}")

class AnalyzeRequest(BaseModel):
    content: str
    type: str  # 'email', 'sms', 'url'

class AnalyzeResponse(BaseModel):
    risk_score: int
    risk_level: str
    explanation: str
    suggestions: list

class HealthCheck(BaseModel):
    status: str
    version: str

@app.get("/health", response_model=HealthCheck)
async def health_check():
    return HealthCheck(status="healthy", version="1.0.0")

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    content = request.content.strip()
    content_type = request.type.lower()

    # Validation
    if not content:
        raise HTTPException(status_code=400, detail="Content cannot be empty")
    if content_type not in ["email", "sms", "url"]:
        raise HTTPException(status_code=400, detail="Invalid type. Must be 'email', 'sms', or 'url'")

    # Predict using ML model
    risk_score = predict_phishing(content, content_type)
    risk_level = "Low" if risk_score < 30 else "Medium" if risk_score < 70 else "High"
    explanation = explain_phishing(content, content_type)
    suggestions = generate_suggestions(risk_level, content_type)

    # URL specific checks
    urls = []
    if content_type == "email":
        urls = extract_urls_from_email(content)
    elif content_type == "url":
        urls = [content]
    
    for url in urls:
        url_result = check_url_safety(url)
        if not url_result["is_safe"]:
            risk_score = min(100, risk_score + 20)
            risk_level = "High"

    # Store in DB
    scan_doc = {
        "content": content[:500],  # Store truncated content
        "type": content_type,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "explanation": explanation,
        "timestamp": datetime.utcnow()
    }
    result = scans_collection.insert_one(scan_doc)

    return AnalyzeResponse(
        risk_score=risk_score,
        risk_level=risk_level,
        explanation=explanation,
        suggestions=suggestions
    )

@app.get("/stats")
async def get_stats():
    """Get statistics about scans"""
    total = scans_collection.count_documents({})
    high_risk = scans_collection.count_documents({"risk_level": "High"})
    medium_risk = scans_collection.count_documents({"risk_level": "Medium"})
    
    return {
        "total_scans": total,
        "high_risk": high_risk,
        "medium_risk": medium_risk,
        "low_risk": total - high_risk - medium_risk
    }

@app.get("/recent-threats")
async def get_recent_threats(limit: int = 10):
    """Get recent high-risk scans"""
    threats = list(scans_collection.find(
        {"risk_level": "High"}
    ).sort("timestamp", -1).limit(limit))
    
    # Convert ObjectId to string for JSON serialization
    for threat in threats:
        threat["_id"] = str(threat["_id"])
    
    return threats

def generate_suggestions(risk_level: str, content_type: str) -> list:
    if risk_level == "High":
        if content_type == "url":
            return ["Do not click this link", "Verify through official website", "Report to your email provider"]
        else:
            return ["Do not respond or click links", "Contact sender directly via known channels", "Report as phishing"]
    elif risk_level == "Medium":
        return ["Proceed with caution", "Verify the information independently", "Check sender identity"]
    else:
        return ["Content appears safe", "No action needed"]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)