# FastAPI Hello World

A minimal FastAPI app with a root endpoint and a health check.

## Run locally

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the development server:

   ```bash
   uvicorn main:app --reload
   ```

Open http://127.0.0.1:8000 for the hello-world response.

- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health
