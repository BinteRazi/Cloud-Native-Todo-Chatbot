import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from models import engine
from routes_old import router
from routes.tasks import router as tasks_router
from app.api.v1.endpoints.agent import router as agent_router

# Create FastAPI app
app = FastAPI(
    title="Todo API",
    description="Secure, performant Todo API with JWT authentication",
    version="1.0.0",
    openapi_tags=[
        {
            "name": "tasks",
            "description": "Operations with tasks. All operations require authentication and enforce user isolation."
        }
    ]
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Frontend development server
        "http://localhost:3001",  # Alternative port
        "http://127.0.0.1:3000",  # Alternative localhost format
        "http://127.0.0.1:3001",  # Alternative port
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose authorization header for JWT
    expose_headers=["Authorization"]
)

# Include routes
app.include_router(router)
app.include_router(tasks_router)
app.include_router(agent_router, prefix="/api/{user_id}", tags=["agent"])

@app.on_event("startup")
async def on_startup():
    """Create database tables on startup."""
    SQLModel.metadata.create_all(engine)

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"message": "Todo API is running", "status": "healthy"}

@app.get("/health")
async def health_check():
    """Detailed health check endpoint."""
    return {
        "status": "healthy",
        "service": "Todo API",
        "version": "1.0.0",
        "database": "connected"  # In a real app, you'd check actual db connection
    }