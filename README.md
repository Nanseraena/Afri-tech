<<<<<<< HEAD
# African Tech Opportunity Tracker

A full-stack opportunity tracker for African early-career technologists.

## Run locally

1. Copy `backend/.env.example` to `backend/.env`, set `DATABASE_URL` (or leave it unset for local SQLite development). Copy `frontend/.env.local.example` to `frontend/.env.local` if the API location differs.
2. Backend: `cd backend && python -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python manage.py migrate && .venv/bin/python manage.py runserver`
3. Frontend: `cd frontend && npm install && npm run dev`

The API is at `http://localhost:8000/api/`; Next.js runs at `http://localhost:3000`.

Demo records are explicitly marked as demo data. Production deployment should set secure environment variables and use PostgreSQL.

## API surface

`/api/opportunities/` supports filtering, search, ordering and pagination. JWT tokens are issued from `/api/auth/token/`; authenticated users can only read or modify their own `/api/saved-opportunities/`, `/api/applications/`, application history and `/api/profile/` data.
=======
# Afri-tech
African Tech Opportunity Tracker.
>>>>>>> a03458b7fbda8df2ceb337f892a0947d3093b170
