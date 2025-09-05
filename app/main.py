import os
import sys
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.database import engine, Base
# Import all models to ensure they are registered with SQLAlchemy
from models import *

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

# Handle both relative and absolute imports for flexibility
try:
    # Try relative import (when run as module)
    from .routers.lesson_plans_router import router as lesson_plans_router
except ImportError:
    # Fallback to absolute import (when run directly)
    # Add the parent directory to sys.path to resolve absolute imports
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from app.routers.lesson_plans_router import router as lesson_plans_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Membuat tabel di database saat aplikasi pertama kali dijalankan
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all) # Hati-hati, ini akan menghapus tabel
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="Rancang Ajar API",
    description="Backend API for Rancang Ajar application",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(lesson_plans_router, prefix="/lesson-plans", tags=["Lesson Plans"])

@app.get("/")
async def root():
    return {"message": "Rancang Ajar API is running"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "0.0.0.0")

    uvicorn.run(app, host=host, port=port)
