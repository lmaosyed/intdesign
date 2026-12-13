# RoomViz

A furniture-catalog and room-visualization prototype with a browser preview and asynchronous model/render jobs.

**Stack:** Next.js, React, FastAPI, PostgreSQL, Redis, Celery, trimesh.

## What you can explore

- Catalog browsing, furniture detail pages, and browser model previews.
- Photo-based render workflow and background job status APIs.
- Mock external-service mode for evaluation without paid provider keys.

## Quick start

Run from the repository root. Python commands assume Python 3.12; JavaScript projects use Node.js 24. On Windows, activate virtual environments with `.venv\Scripts\activate`.

```sh
cp .env.example .env
docker compose up --build
# In another terminal:
docker compose exec backend python /workspace-scripts/seed_catalog.py --count 10
```

http://localhost:3000 (API: http://localhost:8000/docs)

## How it works

Catalog selection → browser preview or uploaded photo → background job → stored model/render → result view.

`frontend/app/` contains pages; `backend/routers/` exposes jobs and catalog APIs; `backend/services/` integrates providers; `backend/workers/` runs tasks; `scripts/` seeds the catalog.

## Validate changes

```sh
cd frontend
npm ci
npm run build
```

See [verification notes](docs/VERIFICATION.md) for the checks performed and their boundaries.

## Scope and limitations

The default mode uses mock provider data. Real product retrieval, model generation, photorealistic rendering, and mobile AR require separately configured services and compatible devices. This is a local prototype without production authentication or quotas; keep it on localhost.

Local credentials, personal records, uploads, recordings, and generated model/data files are excluded. See [security notes](SECURITY.md) and [contributing](CONTRIBUTING.md).
