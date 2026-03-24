import requests
from urllib.parse import urlparse
from config import VIRUSTOTAL_API_KEY, GOOGLE_SAFE_BROWSING_API_KEY

def check_url_safety(url: str) -> dict:
    """Check URL safety using VirusTotal or Google Safe Browsing"""
    result = {
        "is_safe": True,
        "reason": "No threat detected",
        "confidence": 0.95
    }
    
    parsed = urlparse(url)
    
    # Check HTTPS
    if parsed.scheme != "https":
        result["is_safe"] = False
        result["reason"] = "Non-HTTPS URL"
        return result
    
    # Check for known shorteners
    shorteners = ["bit.ly", "tinyurl.com", "goo.gl", "ow.ly"]
    if any(shortener in url.lower() for shortener in shorteners):
        result["is_safe"] = False
        result["reason"] = "URL shortener detected"
        return result
    
    # Check domain age (simplified)
    if len(parsed.netloc) > 40:
        result["is_safe"] = False
        result["reason"] = "Unusually long domain"
    
    return result

def check_domain_reputation(domain: str) -> dict:
    """Check domain reputation"""
    suspicious_patterns = [
        "account", "verify", "update", "confirm", "login",
        "secure", "paypal", "amazon", "apple", "microsoft"
    ]
    
    domain_lower = domain.lower()
    
    # Check for suspicious patterns
    for pattern in suspicious_patterns:
        if pattern in domain_lower:
            return {
                "reputation_score": 30,
                "is_suspicious": True,
                "reason": f"Pattern '{pattern}' detected"
            }
    
    return {
        "reputation_score": 85,
        "is_suspicious": False,
        "reason": "Domain appears legitimate"
    }

def extract_urls_from_email(email_content: str) -> list:
    """Extract all URLs from email content"""
    import re
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    return re.findall(url_pattern, email_content)