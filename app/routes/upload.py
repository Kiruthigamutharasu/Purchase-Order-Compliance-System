from fastapi import APIRouter, UploadFile, File, Form, Request
import shutil
import os
import json
from datetime import datetime

from app.services.pdf_service import extract_text
from app.services.validator import validate_po
from app.services.email_service import send_email

# DB imports
from app.models.db import SessionLocal
from app.models.document import Document

router = APIRouter()

UPLOAD_DIR = "data/uploads"

@router.post("/upload")
async def upload_file(request: Request, file: UploadFile = File(...), email: str = Form(...)):
    """
    Upload PDF → Extract → Validate → Save to DB → Send Email → Return Result
    """

    # Ensure upload directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text from PDF
    text = extract_text(file_path)

    # Validate extracted content
    result = validate_po(text)

    # Convert issues list to string for DB
    issues_str = json.dumps(result["issues"]) if result["issues"] else ""

    # ✅ Save result to database
    db = SessionLocal()
    try:
        document = Document(
            filename=file.filename,
            status=result["status"],
            user_email=email,
            issues=issues_str,
            timestamp=datetime.utcnow()
        )
        db.add(document)
        db.commit()
    except Exception as e:
        db.rollback()
        print("DB ERROR:", e)
        return {"error": "Database error occurred"}
    finally:
        db.close()

    # 📧 Send email
    send_email(result, email)

    return result

@router.get("/documents")
async def get_documents():
    """Fetch all documents for Admin Dashboard."""
    db = SessionLocal()
    try:
        docs = db.query(Document).order_by(Document.timestamp.desc()).all()
        return [
            {
                "id": d.id,
                "filename": d.filename,
                "status": d.status,
                "user_email": d.user_email,
                "issues": d.issues,
                "timestamp": d.timestamp.isoformat() if d.timestamp else ""
            }
            for d in docs
        ]
    finally:
        db.close()