# Cheatsheets Server

Django project for the cheatsheets server.

## Setup

1. Create and activate a virtual environment (if not already done):

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run migrations (when you add apps):
   ```powershell
   python manage.py migrate
   ```

4. Start the development server:
   ```powershell
   python manage.py runserver
   ```

   The app will be at http://127.0.0.1:8000/

## Project structure

- `config/` – Django project settings (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- `manage.py` – Django CLI entry point
