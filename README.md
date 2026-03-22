# Axiom MOM Task Tracker 
 
Axiom MOM Task Tracker is an internal web application for converting company Minutes of Meeting (MOM) Word documents into trackable tasks. 
 
## Project Structure 
 
```text 
axiom-mom-tracker/ 
  backend/ 
  frontend/ 
  docs/ 
``` 
 
## Local Setup 
 
### Backend 
 
```bash 
python -m pip install -r backend/requirements.txt 
uvicorn backend.app.main:app --reload 
``` 
 
Backend URLs: 
- API: `http://127.0.0.1:8000` 
- Swagger docs: `http://127.0.0.1:8000/docs` 
 
Optional local backend environment: 
 
```env 
DATABASE_URL=sqlite:///./axiom_mom.db 
``` 
 
### Frontend 
 
```bash 
cd frontend 
npm install 
npm run dev 
``` 
 
Frontend URL: 
- App: `http://localhost:3000` 
 
Frontend environment (`frontend/.env.local`): 
 
```env 
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000 
``` 
 
## Tests 
 
```bash 
python -m unittest backend.tests.test_mom_parser backend.tests.test_api 
``` 
 
## Deployment Files 
 
- `backend/Dockerfile` for Railway deployment 
- `backend/railway.json` for Railway service settings 
- `frontend/vercel.json` for Vercel deployment 
- `.env.example` for required environment values 
- `docs/deployment.md` for deployment steps 
- `docs/client-presentation.md` for client and user training 
 
## Production Notes 
 
- Production database target: Supabase PostgreSQL 
- Production backend target: Railway 
- Production frontend target: Vercel 
- Current schema is created automatically on backend startup 
- Recommended next hardening step: add Alembic migrations 
