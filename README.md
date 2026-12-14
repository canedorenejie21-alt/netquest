# NetQuest — Gamified Networking Learning Simulator

## Local Development

### Backend (FastAPI + Neon Postgres)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # edit with your Neon credentials
python -m app.init_db   # create tables
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
# From project root
python3 -m http.server 8765
# Open http://127.0.0.1:8765/hahaNetQuest_Auth_Integrated.html
```

### Deploy Backend (Render)
1. Push repo to GitHub
2. Create Render Web Service → Docker → point to `backend/Dockerfile`
3. Set env vars: `DATABASE_URL`, `SECRET_KEY`, `CORS_ORIGINS`
4. Deploy → get public URL (e.g. `https://netquest-api.onrender.com`)

### Deploy Frontend (Vercel/Netlify/GitHub Pages)
1. Update `config.js`: set `window.NETQUEST_API_URL = 'https://your-backend.onrender.com'`
2. Deploy the HTML file + config.js as static site

### Environment Variables
| Variable | Description |
|---|---|
| `DATABASE_URL` | Neon Postgres connection string |
| `SECRET_KEY` | JWT signing key (generate: `python -c "import secrets; print(secrets.token_hex(32))"`) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token TTL (default 30) |
| `CORS_ORIGINS` | Comma-separated allowed origins |