# Purchase Order Compliance Validation System

A full-stack application for automated validation of purchase order (PO) documents against predefined compliance rules. The system extracts text from uploaded PDFs, evaluates them against strict validation criteria, and provides real-time feedback with automated email notifications.

---

## Project Overview

Manual validation of purchase orders is time-consuming and error-prone. This system automates the validation process by:

* Extracting structured data from PDF documents
* Applying deterministic rule-based validation
* Providing immediate approval/rejection results
* Storing validation results for auditing
* Sending structured HTML email notifications

---

## Architecture

The application follows a decoupled client-server architecture:

### Frontend

* Built with Streamlit
* Provides UI for authentication, file upload, and validation results
* Displays dashboards for users and administrators

### Backend

* Built with FastAPI
* Handles API routing, validation logic, and business rules
* Processes PDF files and manages database operations

### Database

* SQLite with SQLAlchemy ORM
* Stores document metadata, validation results, and audit logs

### Authentication

* Google OAuth 2.0 integration
* Secure user identification and role-based access

---

## Key Features

### Authentication

* Secure login using Google OAuth
* Role-based access control (User and Admin views)

### Dual Dashboard System

* **User Dashboard**: Upload documents and view validation results
* **Admin Dashboard**: View system-wide audit logs and document history

### Rule-Based Validation Engine

The system validates purchase orders using deterministic regex-based rules instead of AI-based parsing to ensure accuracy and reliability.

Validation checks include:

* PO Number
* Vendor Name
* Date of Issue
* Total Amount
* Currency
* Tax Details
* Line Items
* Terms and Conditions
* Authorized Signature
* Address Details

Documents failing any rule are marked as **Rejected**, with detailed issue reporting.

---

## Document Processing

* Uses `pdfplumber` for text extraction from PDF files
* Applies case-insensitive regex matching for validation
* Ensures consistent and predictable results

---

## Email Notification System

* Automatically sends validation results via email
* Uses SMTP with HTML-formatted messages
* Provides structured issue summaries for rejected documents

---

## Project Structure

```id="6t6r2j"
app/
 ├── routes/        # API endpoints
 ├── services/      # Business logic (validation, email, PDF processing)
 ├── models/        # Database models
 ├── schemas/       # Request/response validation
 ├── config/        # Configuration management
 └── main.py        # Application entry point

frontend/
 └── app.py         # Streamlit UI

Screenshots/
 └── ...            # UI previews
```

---

## How It Works

1. User logs in via Google OAuth
2. Uploads a purchase order PDF
3. Backend extracts text using pdfplumber
4. Validation engine checks compliance rules
5. Result is stored in the database
6. Email notification is sent
7. Results are displayed in the UI

---

## Setup Instructions

### 1. Install Dependencies

```bash id="2rw6xv"
pip install -r requirements.txt
```

---

### 2. Configure Environment Variables

```bash id="41k3j4"
cp .env.example .env
```

Provide:

* Google OAuth credentials
* SMTP credentials

---

### 3. Run Backend

```bash id="zjqkkj"
uvicorn app.main:app --reload
```

---

### 4. Run Frontend

```bash id="vwr0ji"
streamlit run frontend/app.py
```

---

## Design Decisions

* Used deterministic regex validation instead of AI to ensure predictable and auditable results
* Separated business logic into service layer for maintainability
* Implemented role-based access for administrative visibility
* Used HTML email formatting for improved user experience

---

## Challenges Solved

### Reliable Document Validation

Handled inconsistent PDF formats using flexible regex patterns and case-insensitive matching.

### Secure Authentication Flow

Implemented OAuth without relying on heavy session frameworks, ensuring stable and stateless communication.

### Clean Architecture

Maintained separation between API, services, and UI for scalability and clarity.

---

## Future Enhancements

* OCR support for scanned PDFs
* Configurable validation rules (dynamic rule engine)
* Cloud storage for uploaded documents
* Deployment using Docker and cloud platforms

---

## Author

Kiruthigamutharasu

---

