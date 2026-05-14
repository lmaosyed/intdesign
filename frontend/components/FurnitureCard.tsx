import type { FurnitureItem } from "@/lib/types";
import {
  formatPrice,
  prettyCategory,
  resolveShopUrl,
  resolveThumbnailUrl
} from "@/lib/presentation";

type FurnitureCardProps = {
  item: FurnitureItem;
};

export function FurnitureCard({ item }: FurnitureCardProps) {
  const shopUrl = resolveShopUrl(item);
  const imageUrl = resolveThumbnailUrl(item);

  return (
    <article className="furniture-card">
      <div className="card-image-wrap">
        <div className="card-image-shell">
          <img src={imageUrl} alt={item.name} className="card-image" />
        </div>
        <div className="card-overlay">
          <a className="card-overlay-button" href={`/furniture/${item.id}`}>
            View in AR
          </a>
        </div>
        <span className="card-pill muted">Amazon Beta</span>
        <span className="card-pill bright">AR Ready</span>
      </div>
      <div className="card-body">
        <p className="card-category">{prettyCategory(item.category)}</p>
        <h3 className="card-title">{item.name}</h3>
        <p className="card-brand">
          {item.brand || "RoomViz"} · {String(item.details_json?.material || "Curated finish")}
        </p>
        <div className="card-meta">
          <div>
            <div className="card-price">{formatPrice(item.price_inr)}</div>
            <div className="card-dims">
              {item.width_cm} × {item.depth_cm} × {item.height_cm} cm
            </div>
          </div>
          <a className="text-link" href={shopUrl} target="_blank" rel="noreferrer">
            Amazon
          </a>
        </div>
      </div>
    </article>
  );
}
