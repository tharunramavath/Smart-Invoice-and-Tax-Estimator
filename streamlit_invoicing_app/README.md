# Streamlit Invoicing & Expense Management App

A modern, modular Streamlit app for invoicing, expense tracking, tax estimation, and analytics.

## Features
- User authentication (streamlit-authenticator)
- Client & payment management
- Invoice creation (PDF export)
- Expense management with OCR
- Tax estimation via APIs
- Dashboard & analytics

## Setup

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the app:
   ```powershell
   streamlit run app.py
   ```

## Folder Structure
- `app.py` — Main Streamlit app
- `db/` — Database models & setup
- `auth/` — Authentication logic
- `modules/` — Invoicing, clients, expenses, tax, dashboard
- `static/` — Assets (logo, etc.)
- `requirements.txt` — Python dependencies

---

Built with ❤️ using Streamlit.
