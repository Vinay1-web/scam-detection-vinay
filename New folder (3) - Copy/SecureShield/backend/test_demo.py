"""
Phish Hunter AI - Testing & Demo Script
This script demonstrates how to use the Phish Hunter AI API
Run this after starting both backend and frontend servers
"""

import requests
import json
from typing import Dict, Any

# API Configuration
API_BASE_URL = "http://localhost:8000"

class PhishHunterDemo:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
    
    def check_health(self) -> Dict[str, Any]:
        """Check if API is running"""
        response = requests.get(f"{self.base_url}/health")
        return response.json()
    
    def analyze_content(self, content: str, content_type: str) -> Dict[str, Any]:
        """Analyze content for phishing"""
        payload = {
            "content": content,
            "type": content_type
        }
        response = requests.post(
            f"{self.base_url}/analyze",
            json=payload
        )
        return response.json()
    
    def get_stats(self) -> Dict[str, Any]:
        """Get scanning statistics"""
        response = requests.get(f"{self.base_url}/stats")
        return response.json()
    
    def get_recent_threats(self, limit: int = 5) -> list:
        """Get recent high-risk scans"""
        response = requests.get(
            f"{self.base_url}/recent-threats",
            params={"limit": limit}
        )
        return response.json()
    
    def print_result(self, result: Dict[str, Any]) -> None:
        """Pretty print the result"""
        print("\n" + "="*60)
        print("PHISH HUNTER AI - SCAN RESULT")
        print("="*60)
        print(f"Risk Score: {result['risk_score']}/100")
        print(f"Risk Level: {result['risk_level'].upper()}")
        print(f"Explanation: {result['explanation']}")
        print("\nRecommendations:")
        for i, suggestion in enumerate(result['suggestions'], 1):
            print(f"  {i}. {suggestion}")
        print("="*60 + "\n")

# Test Cases
TEST_CASES = {
    "email": [
        {
            "name": "Phishing Email - Account Verification",
            "content": "Dear Customer, Your account has been suspended. Please verify your account immediately by clicking the link below to confirm your identity and avoid permanent suspension. Click Here: http://verify-account-no.xyz/confirm"
        },
        {
            "name": "Legitimate Email - Order Confirmation",
            "content": "Thank you for your order! Your order #12345 has been confirmed. You will receive a tracking number shortly via email. No action needed at this time."
        }
    ],
    "sms": [
        {
            "name": "Phishing SMS - OTP Scam",
            "content": "URGENT: Your bank account requires immediate verification. Enter OTP code at bit.ly/bankverify. Do not share this message!"
        },
        {
            "name": "Legitimate SMS - Package Delivery",
            "content": "Your package is on its way! Expected delivery: Tomorrow. Track it at www.carrier.com"
        }
    ],
    "url": [
        {
            "name": "Phishing URL - Suspicious Domain",
            "content": "http://paypal-account-verify-now.xyz/confirm"
        },
        {
            "name": "Legitimate URL - Official Domain",
            "content": "https://www.google.com"
        }
    ]
}

def run_demo():
    """Run the demo"""
    demo = PhishHunterDemo()
    
    print("\n" + "="*60)
    print("PHISH HUNTER AI - DEMONSTRATION")
    print("="*60 + "\n")
    
    # Check health
    print("1. Checking API Health...")
    try:
        health = demo.check_health()
        print(f"   Status: {health['status']} (v{health['version']})\n")
    except requests.exceptions.ConnectionError:
        print("   ERROR: Cannot connect to API. Make sure backend is running!")
        print("   Run: python main.py")
        return
    
    # Test each content type
    for content_type, test_cases in TEST_CASES.items():
        print(f"\n2. Testing {content_type.upper()} Analysis")
        print("-" * 60)
        
        for test_case in test_cases:
            print(f"\nTest: {test_case['name']}")
            result = demo.analyze_content(test_case['content'], content_type)
            demo.print_result(result)
    
    # Get statistics
    print("\n3. Retrieving Statistics...")
    print("-" * 60)
    stats = demo.get_stats()
    print(f"Total Scans: {stats['total_scans']}")
    print(f"High Risk: {stats['high_risk']}")
    print(f"Medium Risk: {stats['medium_risk']}")
    print(f"Low Risk: {stats['low_risk']}")
    
    # Get recent threats
    print("\n4. Recent Threats (Last 5)...")
    print("-" * 60)
    threats = demo.get_recent_threats(5)
    if threats:
        for threat in threats:
            print(f"Type: {threat['type']:6} | Risk: {threat['risk_level']:6} | Score: {threat['risk_score']:3}")
    else:
        print("No threats recorded yet")
    
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60)
    print("\nNext Steps:")
    print("1. Open http://localhost:3000 in your browser")
    print("2. Try scanning different types of content")
    print("3. Visit http://localhost:3000/dashboard for statistics")
    print("4. Check http://localhost:8000/docs for full API documentation")
    print()

if __name__ == "__main__":
    run_demo()
