from fastapi import APIRouter, Depends, HTTPException, status, Request
from typing import Dict, Any
import httpx
import os

from ..middleware import verify_jwt

router = APIRouter()

# Get the Phase-III backend URL from environment variables
PHASE_III_BACKEND_URL = os.getenv("PHASE_III_BACKEND_URL", "http://localhost:8002")

@router.post("/{user_id}")
async def chat_proxy(
    user_id: str,
    request: Request
):
    """
    Proxy endpoint that forwards chat requests to Phase-III backend.
    """
    # Verify JWT token from request headers
    await verify_jwt(request)

    # Get the authenticated user ID from request state
    authenticated_user_id = getattr(request.state, 'user_id', None)
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this user's chat"
        )

    # Read the JSON body from the request
    try:
        body = await request.json()
        message = body.get("message")
        conversation_id = body.get("conversation_id")
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400,
            detail="Invalid JSON in request body"
        )

    # Validate that message is provided
    if not message:
        raise HTTPException(
            status_code=status.HTTP_422,
            detail="Message field is required"
        )

    # Prepare the request to forward to Phase-III backend
    forward_url = f"{PHASE_III_BACKEND_URL}/v1/chat/{user_id}"

    # Extract the authorization header to forward
    auth_header = request.headers.get("authorization")

    # Prepare the payload
    payload = {
        "message": message,
        "conversation_id": conversation_id
    }

    # Prepare headers for forwarding
    forward_headers = {
        "Content-Type": "application/json"
    }
    if auth_header:
        forward_headers["Authorization"] = auth_header

    try:
        # Forward the request to Phase-III backend
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                forward_url,
                json=payload,
                headers=forward_headers
            )

            if response.status_code >= 400:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Error from Phase-III backend: {response.text}"
                )

            return response.json()

    except httpx.RequestError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Request to Phase-III backend failed: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )