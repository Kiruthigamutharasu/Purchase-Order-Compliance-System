import os
from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv

from app.routes import upload, auth

load_dotenv()

app = FastAPI(title="PO Validation System")

# 🔐 Required for OAuth session handling
app.add_middleware(SessionMiddleware, secret_key=os.getenv("SECRET_KEY", "your_secret_key_123"))

# Routes
app.include_router(upload.router)
app.include_router(auth.router)