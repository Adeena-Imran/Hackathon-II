"""
Comprehensive diagnostic script for Phase-III chatbot
"""
import requests
import json
import sys

print("="*60)
print("PHASE-III CHATBOT DIAGNOSTIC TOOL")
print("="*60)

# Test 1: Backend Health Checks
print("\n[1] Testing Backend Health...")
try:
    r2 = requests.get("http://localhost:8000/health", timeout=5)
    print(f"[OK] Phase-II Backend: {r2.status_code} - {r2.json()}")
except Exception as e:
    print(f"[ERROR] Phase-II Backend: ERROR - {e}")
    sys.exit(1)

try:
    r3 = requests.get("http://localhost:8002/health", timeout=5)
    print(f"[OK] Phase-III Backend: {r3.status_code} - {r3.json()}")
except Exception as e:
    print(f"[ERROR] Phase-III Backend: ERROR - {e}")
    print("  -> Make sure Phase-III backend is running: python start_server.py")
    sys.exit(1)

# Test 2: Check if chat endpoint exists
print("\n[2] Testing Chat Endpoint Availability...")
test_user_id = "f7f5231d-f751-4e3e-97aa-6f39ea22b891"
response = requests.post(
    f"http://localhost:8000/v1/chat/{test_user_id}",
    json={"message": "test"},
    headers={"Content-Type": "application/json"}
)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.text[:200]}")

if response.status_code == 404:
    print("\n[ERROR] ISSUE FOUND: Chat endpoint not found (404)")
    print("  -> Phase-II backend needs to be restarted")
    print("  -> Stop the server (Ctrl+C) and restart:")
    print("     cd Phase-II/backend")
    print("     python -m uvicorn src.main:app --reload --port 8000")
    sys.exit(1)
elif response.status_code == 401:
    print("\n[OK] Chat endpoint exists (401 = needs authentication)")
elif response.status_code == 500:
    print("\n[ERROR] ISSUE FOUND: Internal Server Error (500)")
    print("  -> Check the Phase-II backend terminal for error details")
    print("  -> Look for lines starting with 'ERROR:' or 'Traceback'")
    print(f"\nFull error response:\n{response.text}")
    sys.exit(1)
else:
    print(f"\n[?] Unexpected status code: {response.status_code}")

# Test 3: Test Phase-III directly
print("\n[3] Testing Phase-III Backend Directly...")
response = requests.post(
    f"http://localhost:8002/v1/chat/{test_user_id}",
    json={"message": "test"},
    headers={"Content-Type": "application/json"}
)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.text[:200]}")

if response.status_code == 500:
    print("\n[ERROR] ISSUE FOUND: Phase-III backend error (500)")
    print("  -> Check the Phase-III backend terminal for error details")
    print(f"\nFull error response:\n{response.text}")
    sys.exit(1)

# Test 4: Check environment variables
print("\n[4] Checking Environment Variables...")
import os
from dotenv import load_dotenv

os.chdir("Phase-III")
load_dotenv()

required_vars = ["GROQ_API_KEY", "BETTER_AUTH_SECRET", "NEON_DATABASE_URL"]
all_set = True
for var in required_vars:
    value = os.getenv(var)
    if value:
        print(f"[OK] {var}: SET ({value[:20]}...)")
    else:
        print(f"[ERROR] {var}: MISSING")
        all_set = False

if not all_set:
    print("\n[ERROR] ISSUE FOUND: Missing environment variables")
    print("  -> Check Phase-III/.env file")
    sys.exit(1)

print("\n" + "="*60)
print("DIAGNOSTIC COMPLETE")
print("="*60)
print("\nIf you're still getting errors, please copy the error")
print("messages from your terminal and share them.")
