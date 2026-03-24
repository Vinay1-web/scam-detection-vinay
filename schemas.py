from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class ScanLog(BaseModel):
    content: str
    type: str  # 'email', 'sms', 'url'
    risk_score: int
    risk_level: str
    explanation: str
    timestamp: datetime
    user_id: Optional[str] = None

class DomainReputation(BaseModel):
    domain: str
    reputation_score: int
    is_blacklisted: bool
    last_updated: datetime

class ThreatAlert(BaseModel):
    scan_id: str
    alert_type: str
    severity: str
    message: str
    created_at: datetime
    resolved: bool = False

class User(BaseModel):
    username: str
    email: str
    password_hash: str
    is_admin: bool = False
    created_at: datetime