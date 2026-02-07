import asyncio
import aiohttp
import json
from datetime import datetime, timedelta
from jose import jwt

# Configuration
SECRET_KEY = "3119178df7c475e8aa801ac9cf76a330b4822b7df3da972a9e901cda79a53eb9"
ALGORITHM = "HS256"

def create_test_token():
    """Create a test JWT token for authentication"""
    # Create payload with expiration
    expire = datetime.utcnow() + timedelta(days=1)
    payload = {
        "sub": "test-user-id-12345",
        "exp": expire,
        "iat": datetime.utcnow(),
        "user_id": "test-user-id-12345"
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

async def test_phase3_chat():
    """Test the Phase-III chat endpoint"""
    # Create a test token
    token = create_test_token()

    # Test data
    user_id = "test-user-id-12345"
    message_data = {
        "message": "Hello, can you help me add a task?",
        "conversation_id": None
    }

    url = f"http://localhost:8002/v1/chat/{user_id}"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    print(f"Testing Phase-III endpoint: {url}")
    print(f"Headers: {headers}")
    print(f"Payload: {message_data}")

    try:
        async with aiohttp.ClientSession() as session:
            response = await session.post(url, json=message_data, headers=headers)

            print(f"Response status: {response.status}")

            if response.status == 200:
                result = await response.json()
                print(f"Success! Response: {result}")
            else:
                error_text = await response.text()
                print(f"Error response: {error_text}")

    except Exception as e:
        print(f"Exception occurred: {e}")

if __name__ == "__main__":
    asyncio.run(test_phase3_chat())