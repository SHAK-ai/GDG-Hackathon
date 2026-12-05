# EduAvatar development

From the repository root, activate the venv with `\.venv\Scripts\Activate.ps1`, then run `$env:PYTHONPATH="backend"; python -m uvicorn app.main:app --app-dir backend --reload --port 8000`.

In a second terminal run `cd frontend; npm install; npm run dev`.

Copy `.env.example` to `.env`, generate a Fernet key, and keep Tavus credentials server-side.

Deployment must use HTTPS/WSS behind a TLS reverse proxy. The backend includes an application-encryption helper for sensitive stored text. Strict client-to-provider end-to-end encryption is not possible when Tavus or an LLM must process lesson content.
