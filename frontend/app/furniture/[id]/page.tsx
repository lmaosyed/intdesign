import { getFurniture } from "@/lib/api";
import {
  formatPrice,
  resolveShopUrl,
  resolveThumbnailUrl
} from "@/lib/presentation";

type FurnitureDetailPageProps = {
  params: Promise<{ id: string }>;
};

export default async function FurnitureDetailPage({ params }: FurnitureDetailPageProps) {
  const item = await getFurniture((await params).id);
  const features = (item.details_json?.features as string[] | undefined) || [];
  const colors = (item.details_json?.colors_available as string[] | undefined) || [];
  const imageUrl = resolveThumbnailUrl(item);
  const shopUrl = resolveShopUrl(item);

  return (
    <main className="section-shell">
      <div className="detail-layout">
        <div className="detail-visual-shell">
          <img src={imageUrl} alt={item.name} className="detail-image" />
          <div className="thumbnail-row" style={{ marginTop: 14 }}>
            <div className="thumbnail-chip">
              <img src={imageUrl} alt="" />
            </div>
            <div className="thumbnail-chip">
              <img src={imageUrl} alt="" style={{ filter: "saturate(0.6)" }} />
            </div>
            <div className="thumbnail-chip">
              <img src={imageUrl} alt="" style={{ filter: "brightness(0.8)" }} />
            </div>
          </div>
        </div>

        <div className="detail-panel">
          <p className="detail-source">
            {item.brand || "RoomViz"} · Amazon India search beta · AR-ready listing
          </p>
          <h1 className="detail-name">{item.name}</h1>
          <p className="detail-copy">{item.description}</p>
          <div className="detail-price">{formatPrice(item.price_inr)}</div>

          <div className="spec-grid" style={{ marginTop: 24 }}>
            <div className="spec-card">
              <span>Width</span>
              <strong>{item.width_cm} cm</strong>
            </div>
            <div className="spec-card">
              <span>Depth</span>
              <strong>{item.depth_cm} cm</strong>
            </div>
            <div className="spec-card">
              <span>Height</span>
              <strong>{item.height_cm} cm</strong>
            </div>
          </div>

          {colors.length ? (
            <p className="detail-copy" style={{ marginTop: 22 }}>
              Available finishes: {colors.join(", ")}
            </p>
          ) : null}

          <ul className="detail-feature-list">
            {features.map((feature) => (
              <li key={feature}>{feature}</li>
            ))}
          </ul>

          <div className="detail-actions">
            <a className="button button-solid" href={`/ar?id=${item.id}`}>
              Launch AR
            </a>
            <a className="button button-outline" href={`/preview?id=${item.id}`}>
              Upload Room Photo
            </a>
            <a
              className="button button-outline"
              href={shopUrl}
              rel="noreferrer"
              target="_blank"
            >
              View on Amazon
            </a>
          </div>
        </div>
      </div>
    </main>
  );
}
