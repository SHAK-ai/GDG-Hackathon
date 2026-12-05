# EduAvatar

Agentic 3D AI Teacher MVP.

## Run on Windows PowerShell

From the repository root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the backend in terminal 1:

```powershell
$env:PYTHONPATH="backend"
python -m uvicorn app.main:app --app-dir backend --reload --port 8000
```

Start the frontend in terminal 2:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Create an account, choose a topic, start a lesson, ask a doubt, and submit an evaluation.

Copy `.env.example` to `.env` before deployment. Tavus and Groq are optional; without their keys the app uses safe local fallbacks. Never put API keys in frontend code or commit `.env`.

For production, terminate HTTPS/WSS at a reverse proxy and replace the development secrets in `.env`.
