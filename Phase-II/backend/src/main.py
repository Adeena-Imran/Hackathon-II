from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from src.api.v1.router import api_router
from src.database import init_db
from src.logging import LoggingMiddleware

app = FastAPI(title="Evolution of Todo API")
app.add_middleware(LoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # Log the error here in a real app
    return JSONResponse(
        status_code=500,
        content={"message": "An unexpected error occurred", "detail": str(exc)},
    )

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(api_router, prefix="/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Evolution of Todo API"}
