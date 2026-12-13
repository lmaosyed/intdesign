# Architecture

A furniture-catalog and room-visualization prototype with a browser preview and asynchronous model/render jobs.

## Data flow

Catalog selection → browser preview or uploaded photo → background job → stored model/render → result view.

## Code map

`frontend/app/` contains pages; `backend/routers/` exposes jobs and catalog APIs; `backend/services/` integrates providers; `backend/workers/` runs tasks; `scripts/` seeds the catalog.

## Boundaries

The default mode uses mock provider data. Real product retrieval, model generation, photorealistic rendering, and mobile AR require separately configured services and compatible devices. This is a local prototype without production authentication or quotas; keep it on localhost.
