import { mockCatalogResponse, mockFurniture } from "@/lib/mock-data";
import type { AnalyticsItem, CatalogResponse, FurnitureItem, RenderStatus } from "@/lib/types";

const configuredApiUrl = process.env.NEXT_PUBLIC_API_URL;

function isInternalApiUrl(url: string) {
  return ["localhost", "127.0.0.1", "backend", "0.0.0.0"].some((token) => url.includes(token));
}

function getApiBaseUrl() {
  if (typeof window === "undefined") {
    if (configuredApiUrl && !isInternalApiUrl(configuredApiUrl)) {
      return configuredApiUrl;
    }
    return "http://backend:8000";
  }

  if (configuredApiUrl && !isInternalApiUrl(configuredApiUrl)) {
    return configuredApiUrl;
  }

  return `${window.location.protocol}//${window.location.hostname}:8000`;
}

async function request<T>(path: string, init?: RequestInit, fallback?: T): Promise<T> {
  try {
    const response = await fetch(`${getApiBaseUrl()}${path}`, {
      ...init,
      cache: "no-store"
    });

    if (!response.ok) {
      throw new Error(`API request failed for ${path}`);
    }

    return (await response.json()) as T;
  } catch (error) {
    if (fallback !== undefined) {
      return fallback;
    }
    throw error;
  }
}

export async function getCatalog(category?: string): Promise<CatalogResponse> {
  const suffix = category ? `?category=${encodeURIComponent(category)}` : "";
  const fallback = category
    ? {
        items: mockFurniture.filter((item) => item.category === category),
        total: mockFurniture.filter((item) => item.category === category).length
      }
    : mockCatalogResponse;
  return request<CatalogResponse>(`/catalog${suffix}`, undefined, fallback);
}

export async function searchCatalog(category?: string, query?: string): Promise<CatalogResponse> {
  const params = new URLSearchParams();
  if (category) params.set("category", category);
  if (query) params.set("q", query);
  const suffix = params.size ? `?${params.toString()}` : "";

  const normalized = query?.trim().toLowerCase() || "";
  const filtered = mockFurniture.filter((item) => {
    const categoryMatch = category ? item.category === category : true;
    const queryMatch = normalized
      ? [item.name, item.brand || "", item.category, String(item.details_json?.material || "")]
          .join(" ")
          .toLowerCase()
          .includes(normalized)
      : true;
    return categoryMatch && queryMatch;
  });

  return request<CatalogResponse>(
    `/catalog${suffix}`,
    undefined,
    {
      items: filtered,
      total: filtered.length
    }
  );
}

export async function getFurniture(id: string): Promise<FurnitureItem> {
  return request<FurnitureItem>(
    `/catalog/${id}`,
    undefined,
    mockFurniture.find((item) => item.id === id) || mockFurniture[0]
  );
}

export async function getTopPlaced(): Promise<AnalyticsItem[]> {
  const response = await request<{ items: AnalyticsItem[] }>(
    "/analytics/top-placed",
    undefined,
    {
      items: [...mockFurniture]
        .sort((a, b) => b.placement_count - a.placement_count)
        .map((item) => ({
        furniture_id: item.id,
        name: item.name,
        category: item.category,
        placement_count: item.placement_count
      }))
    }
  );
  return response.items;
}

export async function trackPlacement(furnitureId: string): Promise<void> {
  await request(
    "/analytics/placement",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ furniture_id: furnitureId })
    },
    undefined
  );
}

export async function submitRenderJob(
  furnitureId: string,
  roomPhoto: File,
  arScreenshot?: File
): Promise<{ job_id: string; status: string }> {
  const formData = new FormData();
  formData.append("furniture_id", furnitureId);
  formData.append("room_photo", roomPhoto);
  if (arScreenshot) {
    formData.append("ar_screenshot", arScreenshot);
  }

  const response = await fetch(`${getApiBaseUrl()}/render/submit`, {
    method: "POST",
    body: formData
  });

  if (!response.ok) {
    const payload = await response.json().catch(() => ({}));
    throw new Error(payload?.detail || "Unable to submit render job.");
  }

  return response.json();
}

export async function getRenderStatus(jobId: string): Promise<RenderStatus> {
  return request<RenderStatus>(`/render/status/${jobId}`);
}

export async function seedCatalog(category?: string, count = 10): Promise<void> {
  await request(
    "/catalog/seed",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ category, count })
    },
    undefined
  );
}
