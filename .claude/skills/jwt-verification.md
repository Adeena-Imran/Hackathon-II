---
name: jwt-verification
description: Implementation and auditing of JWT validation logic within FastAPI and Next.js layers.
version: 1.0.0
---

# JWT Verification Skill

## When to use
Use this skill when implementing middleware for token validation, defining security dependencies in FastAPI, or auditing how tokens are parsed and verified against public keys or secrets.

## Process steps
1.  **Header Extraction**: Identify the authorization scheme (Standard: Bearer token).
2.  **Signature Validation**: Verify the JWT signature using the configured algorithm (e.g., RS256, HS256) and secret/key.
3.  **Claim Verification**: Check standard claims: `exp` (expiration), `nbf` (not before), and `iss` (issuer).
4.  **Payload Extraction**: Extract the user identity (typically `sub` claim) for context propagation.
5.  **Exception Handling**: Map validation failures (expired, malformed, invalid signature) to HTTP 401 Unauthorized with clear WWW-Authenticate headers.

## Output format
A markdown block containing:
- Security dependency code (FastAPI) or Middleware logic (Next.js)
- Error handling strategy
- Validation logic snippet

## Example
### Input
> "Create a FastAPI dependency to verify the JWT from the Authorization header."

### Output
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jose.jwt as jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        return user_id
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
```
