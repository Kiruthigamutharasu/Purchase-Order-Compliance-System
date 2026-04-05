# Purchase Order Compliance Validation System

An automated full-stack application for reviewing and validating purchase order (PO) documents against predefined company terms and conditions. Built with Python, FastAPI, and Streamlit.

---

## 🎯 Project Overview

In many organizations, manually reviewing purchase orders received from vendors is time-consuming and prone to inconsistencies. This system automates the preliminary validation phase. Users can upload a purchase order (PDF), and the system automatically extracts the text and compares it securely against **10 strict internal company rules**. The results are immediately shown on the UI, stored in a database, and an HTML email notification is dispatched to the user.

---

## 🏗️ Architecture & Tech Stack

This project was built following a modern, decoupled **Client-Server architecture**.

- **Frontend (UI & Dashboards):** Built using `Streamlit`. It provides a clean, responsive interface for users to log in, upload documents, and view validation statuses. Streamlit acts as the client that consumes frontend APIs.
- **Backend (API & Logic):** Built using `FastAPI`. It handles complex business logic including PDF parsing, regex-based validation rules, secure routing, and database transactions.
- **Authentication:** Integrated **Google OAuth 2.0**.
- **Database:** `SQLite` orchestrated via `SQLAlchemy` (ORM) to store uploaded document metadata, exact validation issues, statuses, and timestamps.
- **Document Processing:** Used `pdfplumber` to accurately extract textual data from PDF purchase orders.
- **Notifications:** Built-in Python `smtplib` and `email.mime` modules utilized for dispatching professional HTML-styled emails via SMTP.

---

## 🚀 Key Features

### 1. Simple Google Authentication Flow
The system enforces users to log in before uploading. Using `authlib`, the FastAPI backend connects to Google's OAuth endpoints. Upon successful login, the FastAPI server redirects smoothly back to Streamlit, carrying the authenticated user payload.

### 2. Dual-Dashboard System
- **User Dashboard:** Accessible by any authenticated user. Allows uploading PDFs, displays immediate visual feedback (`Approved` or `Rejected` with itemized issues), and triggers the validation pipeline.
- **Admin Dashboard:** Role-based access exclusively restricted to the system administrator (e.g., `keerthikiruthiga2002@gmail.com`). This pane fetches a complete historical audit log of all system validations and displays them in a neat DataFrame.

### 3. Rule-Based Compliance Engine (10 Rules)
Instead of relying on unpredictable AI/LLM parsing, the system uses strict deterministic `Regex` (Regular Expressions) to validate the presence of 10 critical criteria within the PDF text:
1. **PO Number** (`po number`, `po#`, etc.)
2. **Vendor Name** (`vendor`, `supplier`)
3. **Date of Issue** (`date`, `issued on`)
4. **Total Amount** (`total`, `amount due`)
5. **Currency** (`inr`, `usd`, `$`, `₹`)
6. **Tax Details** (`tax`, `gst`, `vat`)
7. **Line Items** (`qty`, `description`, `item`)
8. **Terms & Conditions** (`terms`, `t&c`)
9. **Authorized Signature** (`signature`, `sign`)
10. **Address Details** (`shipping`, `billing`)

*If a document fails **any** of these checks, it is flagged as `Rejected`, and exact missing parameters are logged.*

### 4. Automated HTML Email Notifications
Depending on the validation outcome, an automated email is triggered directly to the uploader's inbox. Using MIME parsing, the emails are constructed in pure HTML to ensure they look professional, presenting issues as bullet points rather than plain text. 

---

## 🛠️ How We Built It (Step-by-Step for Interview Prep)

If asked during an interview *"How did you approach this problem?"*, here is the systematic workflow we followed:

1. **Requirement Analysis:** We identified that the assignment mandated a FastAPI backend, a Python frontend (Streamlit), OAuth, and deterministic rule-based validation.
2. **Database Modeling:** We designed the SQLite schema first using SQLAlchemy. We created a `documents` table to track: `id`, `filename`, `status`, `user_email`, `issues` (JSON stringified), and `timestamp`.
3. **Backend API Construction:** We developed modular FastAPI routes (`/upload`, `/documents`, `/login`, `/auth/callback`). We ensured file upload streams (`UploadFile`) were securely handled and saved temporarily.
4. **Validation Logic Implementation:** We used `pdfplumber` for text extraction. Then, we built the `validate_po()` service heavily utilizing Python's `re` (regex) library to execute case-insensitive parsing of the 10 core conditions.
5. **Frontend Integration:** We authored `frontend/app.py` in Streamlit. We customized the visual layout with sidebars, `st.file_uploader`, conditionally rendered Admin/User views, and managed state using `st.query_params` to process the OAuth callback seamlessness.
6. **Refinement:** Finally, we upgraded the existing plain-text email function into an HTML constructor using `MIMEMultipart`, ensuring the final user experience was premium and compliant.

---

## 💻 How to Run Locally

You must run the backend server and frontend client simultaneously. Open two terminal instances in the root project folder.

### Terminal 1: Backend (FastAPI)
```powershell
# Activate virtual environment
.\venv\Scripts\activate

# Start the uvicorn server
uvicorn app.main:app --reload
```

### Terminal 2: Frontend (Streamlit)
```powershell
# Activate virtual environment
.\venv\Scripts\activate

# Start the Streamlit app
streamlit run frontend/app.py
```
