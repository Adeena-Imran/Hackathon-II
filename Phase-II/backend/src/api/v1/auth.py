import re
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from pydantic import BaseModel, EmailStr, validator
from src.database import get_session
from src.services import auth_service
from datetime import timedelta

router = APIRouter()

class UserAuth(BaseModel):
    email: EmailStr
    password: str

class SignupRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    confirm_password: str

    @validator("password")
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if not re.search(r"\d", v):
            raise ValueError("Password must contain at least one number")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", v):
            raise ValueError("Password must contain at least one special character")
        return v

    @validator("confirm_password")
    def passwords_match(cls, v, values):
        if "password" in values and v != values["password"]:
            raise ValueError("Passwords do not match")
        return v

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    full_name: str

class TokenWithUser(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

@router.post("/signup", response_model=TokenWithUser, status_code=status.HTTP_201_CREATED)
async def signup(user_data: SignupRequest, session: Session = Depends(get_session)):
    try:
        user = auth_service.register_user(
            session,
            email=user_data.email,
            password=user_data.password,
            full_name=user_data.full_name
        )
        access_token = auth_service.create_access_token(data={"sub": str(user.id)})
        return {
            "access_token": access_token,
            "user": {
                "id": str(user.id),
                "email": user.email,
                "name": user.full_name,
                "full_name": user.full_name
            }
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Registration failed: {str(e)}"
        )

@router.post("/login", response_model=TokenWithUser)
async def login(user_data: UserAuth, session: Session = Depends(get_session)):
    user = auth_service.authenticate_user(session, user_data.email, user_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth_service.create_access_token(data={"sub": str(user.id)})
    return {
        "access_token": access_token,
        "user": {
            "id": str(user.id),
            "email": user.email,
            "name": user.full_name,
            "full_name": user.full_name
        }
    }
