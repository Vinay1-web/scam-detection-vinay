import re
from typing import Optional

# Optional: For advanced models (uncomment when installed)
# from transformers import pipeline

def predict_phishing(content: str, content_type: str) -> int:
    """
    Predict phishing risk score (0-100)
    Uses keyword-based scoring and pattern detection
    """
    score = 0
    content_lower = content.lower()
    
    # Phishing keywords
    urgent_keywords = ["urgent", "immediately", "quickly", "now", "asap"]
    action_keywords = ["verify", "confirm", "update", "click", "login", "password", "reset"]
    financial_keywords = ["bank", "account", "payment", "card", "billing", "invoice"]
    threat_keywords = ["suspend", "close", "block", "disable", "limit", "restricted"]
    
    suspicious_keywords = urgent_keywords + action_keywords + financial_keywords + threat_keywords
    
    # Count keyword occurrences
    for keyword in suspicious_keywords:
        count = content_lower.count(keyword)
        if count > 0:
            score += min(count * 5, 30)  # Cap at 30 per keyword type
    
    # URL specific checks
    if content_type == "url":
        if not content.startswith("https://"):
            score += 25
        
        # Check for common phishing URL patterns
        phishing_domains = ["verify", "account", "confirm", "update", "secure", "login"]
        for domain in phishing_domains:
            if domain in content.lower():
                score += 15
        
        # Check for URL shorteners (inherently suspicious)
        shorteners = ["bit.ly", "tinyurl", "goo.gl", "ow.ly", "short.link"]
        if any(s in content.lower() for s in shorteners):
            score += 20
        
        # Check domain length (very long domains are suspicious)
        if len(content) > 100:
            score += 10
    
    # Sender spoofing patterns (for emails)
    if content_type == "email":
        # Check for impersonation attempts
        impersonate_patterns = [
            r"from.*paypal",
            r"from.*amazon",
            r"from.*apple",
            r"from.*microsoft",
            r"from.*bank",
        ]
        for pattern in impersonate_patterns:
            if re.search(pattern, content_lower):
                score += 20
    
    # SMS specific checks
    if content_type == "sms":
        # SMS is inherently limited, so phishing content is more obvious
        if "verify" in content_lower or "confirm" in content_lower:
            score += 15
        if "click" in content_lower or "tap" in content_lower:
            score += 10
    
    # Excessive capitalization (panic tactic)
    uppercase_ratio = sum(1 for c in content if c.isupper()) / max(len(content), 1)
    if uppercase_ratio > 0.3:
        score += 10
    
    # Special characters overuse
    special_chars = sum(1 for c in content if c in "!@#$%^&*()")
    if special_chars > len(content) * 0.1:
        score += 10
    
    # Ensure score is between 0-100
    return min(max(int(score), 0), 100)

def explain_phishing(content: str, content_type: str) -> str:
    """
    Provide human-readable explanation for the risk score
    """
    reasons = []
    content_lower = content.lower()
    
    # Check for urgent language
    if any(word in content_lower for word in ["urgent", "immediately", "quickly", "asap"]):
        reasons.append("Urgent language detected")
    
    # Check for verification requests
    if any(word in content_lower for word in ["verify", "confirm", "validate"]):
        reasons.append("Verification request detected")
    
    # Check for sensitive information requests
    if any(word in content_lower for word in ["password", "account", "credit card", "ssn"]):
        reasons.append("Sensitive information requested")
    
    # URL specific explanation
    if content_type == "url":
        if not content.startswith("https://"):
            reasons.append("Unencrypted HTTP connection (not HTTPS)")
        
        if any(d in content.lower() for d in ["verify", "confirm", "account", "update"]):
            reasons.append("Suspicious domain naming pattern detected")
        
        if any(s in content.lower() for s in ["bit.ly", "tinyurl", "goo.gl"]):
            reasons.append("URL shortener used (hides actual destination)")
    
    # Check for threatening language
    if any(word in content_lower for word in ["suspend", "close", "block", "restricted"]):
        reasons.append("Threatening language detected")
    
    # Bank/Financial mentions
    if any(word in content_lower for word in ["bank", "payment", "card", "billing"]):
        reasons.append("Financial institution mentioned")
    
    # Check for impersonation
    companies = ["paypal", "amazon", "apple", "microsoft", "google", "bank"]
    if any(company in content_lower for company in companies):
        reasons.append("Potential company impersonation")
    
    if not reasons:
        return "No suspicious elements detected. Content appears legitimate."
    
    return "Flagged because: " + " | ".join(reasons)

def get_risk_explanation(risk_score: int) -> str:
    """Get explanation based on risk score"""
    if risk_score < 30:
        return "Low Risk - Content appears to be legitimate. No action needed."
    elif risk_score < 70:
        return "Medium Risk - Contains some suspicious elements. Verify information carefully."
    else:
        return "High Risk - Multiple red flags detected. Do not interact with this content."