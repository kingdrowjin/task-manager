# Task Manager — Frontend (Next.js)

A clean Next.js (App Router) UI for the Task Manager API. Add tasks, mark them
done, and delete them — all talking to the FastAPI backend.

## Tech stack
- Next.js 14 (App Router) · React 18
- Fetch API for talking to the backend

## Run locally
First start the backend (see `../backend/README.md`), then:
```bash
npm install
npm run dev
```
Open http://localhost:3000

## Configure the API URL
By default it calls `http://localhost:8000`. For a deployed backend, create
`.env.local`:
```
NEXT_PUBLIC_API_URL=https://your-backend-url.com
```

## Deploy (free)
- Frontend → Vercel (`vercel` CLI or connect the GitHub repo)
- Backend → Railway or Render
- Put the live backend URL in `NEXT_PUBLIC_API_URL` on Vercel.
