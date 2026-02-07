"""
Test script to verify the chat flow end-to-end
"""
import requests
import json

# Test Phase-II backend health
print("Testing Phase-II backend...")
response = requests.get("http://localhost:8000/health")
print(f"Phase-II Health: {response.status_code} - {response.json()}")

# Test Phase-III backend health
print("\nTesting Phase-III backend...")
response = requests.get("http://localhost:8002/health")
print(f"Phase-III Health: {response.status_code} - {response.json()}")

# Test chat endpoint (will fail without valid token, but shows if endpoint exists)
print("\nTesting chat endpoint (without auth)...")
response = requests.post(
    "http://localhost:8000/v1/chat/f7f5231d-f751-4e3e-97aa-6f39ea22b891",
    json={"message": "Hello"},
    headers={"Content-Type": "application/json"}
)
print(f"Chat endpoint: {response.status_code}")
print(f"Response: {response.text}")

print("\n" + "="*50)
print("If you see 401 Unauthorized for chat endpoint, that's expected.")
print("If you see 404 Not Found, the Phase-II backend needs restart.")
print("If you see 500 Internal Server Error, check the terminal logs for the error.")
