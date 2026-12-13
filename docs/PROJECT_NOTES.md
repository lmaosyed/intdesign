> Historical project notes. Paths, versions, and feature descriptions may be outdated; use the repository README for current setup and limitations.

# RoomViz

RoomViz is a local-first monorepo for a browser-based furniture visualization product. It combines:

- `frontend/`: Next.js 14 app with the premium editorial UI inspired by your reference HTML
- `backend/`: FastAPI API, PostgreSQL models, Celery workers, local/Supabase storage adapters
- `scripts/`: catalog seeding and quick model-QC helpers

## What Works Now

- Catalog browse, detail pages, AR entry page, photo fallback page, and render result polling UI
- FastAPI endpoints for catalog, model generation, render jobs, and top-placed analytics
- Mock-friendly local development when paid APIs are not configured
- Docker Compose wiring for frontend, backend, Postgres, Redis, and Celery

## Important 2026 Notes

- 8th Wall's hosted platform was retired on **February 28, 2026**. The codebase is structured to support:
  - legacy `NEXT_PUBLIC_EIGHTHWALL_APP_KEY`
  - or a newer self-hosted engine path via `NEXT_PUBLIC_XR_ENGINE_SCRIPT_URL` and `NEXT_PUBLIC_8FRAME_SCRIPT_URL`
- Amazon documents Product Advertising API as deprecated on **May 15, 2026**. The current build keeps Amazon behind a provider boundary and defaults to mock seed data until you decide whether to wire PA API briefly or move to the newer Creators API path.

## Local Setup

1. Copy `.env.example` to `.env`
2. Start the stack:

```bash
docker compose up --build
```

3. Seed the catalog:

```bash
docker compose exec backend python /workspace-scripts/seed_catalog.py --count 10 --reset
```

4. Open:

- Frontend: [http://localhost:3000](http://localhost:3000)
- Backend docs/health endpoints: [http://localhost:8000](http://localhost:8000)

## Manual Steps You Will Eventually Need

### For AR

- Decide whether you want to continue with 8th Wall's new self-hosted engine workflow or swap to another WebAR provider.
- If staying with 8th Wall:
  - obtain the current engine distribution/binary
  - host or place the engine script where the frontend can load it
  - fill `NEXT_PUBLIC_XR_ENGINE_SCRIPT_URL`
  - fill `NEXT_PUBLIC_8FRAME_SCRIPT_URL`

### For AI Renders

- Create a Replicate account
- Generate `REPLICATE_API_TOKEN`
- Pick a concrete model and update `REPLICATE_MODEL` if needed

### For 3D Model Generation

- Create a Meshy account
- Generate `MESHY_API_KEY`

### For Catalog / Affiliate

- Join Amazon's affiliate flow
- Decide whether to use the legacy PA API temporarily or migrate straight to the newer Creators API path
- Fill `AMAZON_PARTNER_TAG` and related credentials only after that decision

## Backend Endpoints

- `GET /catalog`
- `GET /catalog/{id}`
- `POST /catalog/seed`
- `POST /models/generate`
- `GET /models/status/{job_id}`
- `GET /models/{furniture_id}/download`
- `POST /render/submit`
- `GET /render/status/{job_id}`
- `GET /analytics/top-placed`
- `POST /analytics/placement`

## Next Recommended Manual Test Loop

1. Start the app locally
2. Seed the catalog
3. Open the site on desktop and verify browse/detail flow
4. Open it on your phone
5. Test `/ar?id=...` and `/preview?id=...`
6. Upload a room photo and verify the mock render completes
7. After that, we can wire real external services one by one
