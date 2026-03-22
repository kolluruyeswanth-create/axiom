# Deployment Guide

## Architecture

- Frontend: Vercel (root directory `frontend`)
- Backend: Railway using `backend/Dockerfile` (root directory `backend`)
- Database: Supabase PostgreSQL

## 1. Supabase Database

1. Create a new Supabase project.
2. Open `Project Settings` and then `Database`.
3. Copy the PostgreSQL connection string.
4. Convert it to SQLAlchemy format for this backend:

```env
DATABASE_URL=postgresql+psycopg://postgres:[PASSWORD]@[HOST]:5432/postgres?sslmode=require
```

5. Keep this value ready for Railway.

Note:
- This backend currently uses `Base.metadata.create_all()` on startup.
- On first backend boot, the required tables are created automatically.
- For production change control, add Alembic later.

## 2. Backend on Railway

1. Create a new Railway project from this Git repository.
2. Set the Railway service root directory to `backend`.
3. Railway will detect `backend/Dockerfile` and build the API service.
4. Add environment variables in Railway:

```env
DATABASE_URL=postgresql+psycopg://postgres:[PASSWORD]@[HOST]:5432/postgres?sslmode=require
CORS_ORIGINS=["https://your-frontend-project.vercel.app"]
```

5. Deploy the service.
6. Open the generated Railway public URL and verify:

```text
/
/docs
```

Expected result:
- `GET /` returns the API health message
- `GET /docs` opens Swagger UI

## 3. Frontend on Vercel

1. Create a new Vercel project from this Git repository.
2. Set the project root directory to `frontend`.
3. Add the frontend environment variable in Vercel:

```env
NEXT_PUBLIC_API_BASE_URL=https://your-railway-backend.up.railway.app
```

4. Deploy the project.
5. Open the Vercel URL and verify the dashboard, meetings, and tasks pages load.

## 4. Post-Deployment Checks

1. Upload a valid `.docx` MOM file from the Meetings page.
2. Confirm the backend creates one meeting and related tasks.
3. Confirm tasks appear in the Tasks page.
4. Change a task status and verify `PUT /tasks/{task_id}` succeeds.
5. Confirm the data is visible in Supabase tables: `meetings`, `tasks`, `users`, `departments`.

## 5. Local Production-Like Backend Run

From `backend`:

```bash
docker build -t axiom-mom-backend .
docker run -p 8000:8000 --env-file ..\.env.example axiom-mom-backend
```

Replace the placeholder values in `.env.example` before using it as a real env file.
