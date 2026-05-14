export type FurnitureItem = {
  id: string;
  name: string;
  category: string;
  brand: string | null;
  width_cm: number;
  depth_cm: number;
  height_cm: number;
  amazon_asin: string | null;
  affiliate_url: string | null;
  price_inr: number | null;
  thumbnail_url: string;
  glb_url: string | null;
  model_status: string;
  description: string | null;
  details_json: Record<string, unknown> | null;
  placement_count: number;
  created_at: string;
};

export type CatalogResponse = {
  items: FurnitureItem[];
  total: number;
};

export type RenderStatus = {
  status: "queued" | "processing" | "done" | "failed";
  result_url?: string | null;
  error_detail?: string | null;
};

export type AnalyticsItem = {
  furniture_id: string;
  name: string;
  category: string;
  placement_count: number;
};
