# EduAvatar development

Run `uvicorn app.main:app --reload` from `backend/` and `npm install && npm run dev` from `frontend/`.

Copy `.env.example` to `.env`, generate a Fernet key, and keep Tavus credentials server-side.

Deployment must use HTTPS/WSS behind a TLS reverse proxy. The backend includes an application-encryption helper for sensitive stored text. Strict client-to-provider end-to-end encryption is not possible when Tavus or an LLM must process lesson content.
