#!/usr/bin/env python3
import requests
import json
import time

# Give the server a moment to start
time.sleep(2)

BASE_URL = "http://localhost:8000"

print("=" * 60)
print("TESTING SECURESHIELD BACKEND API")
print("=" * 60)

# Test 1: Health endpoint
print("\n1. Testing /health endpoint...")
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 2: Analyze endpoint with email
print("\n2. Testing /analyze endpoint with phishing email...")
try:
    payload = {
        "content": "Click here urgently! Your account needs immediate action. verify your password now: https://bit.ly/fake-verify",
        "type": "email"
    }
    response = requests.post(f"{BASE_URL}/analyze", json=payload)
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 3: Analyze endpoint with URL
print("\n3. Testing /analyze endpoint with suspicious URL...")
try:
    payload = {
        "content": "https://bit.ly/suspicious-domain-login",
        "type": "url"
    }
    response = requests.post(f"{BASE_URL}/analyze", json=payload)
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 4: Stats endpoint
print("\n4. Testing /stats endpoint...")
try:
    response = requests.get(f"{BASE_URL}/stats")
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 5: Recent threats endpoint
print("\n5. Testing /recent-threats endpoint...")
try:
    response = requests.get(f"{BASE_URL}/recent-threats")
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"   ERROR: {e}")

print("\n" + "=" * 60)
print("TESTING COMPLETE")
print("=" * 60)
