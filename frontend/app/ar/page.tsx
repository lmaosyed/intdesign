import { ARScene } from "@/components/ARScene";
import { getFurniture } from "@/lib/api";

type ARPageProps = {
  searchParams: Promise<{ id?: string }>;
};

export default async function ARPage({ searchParams }: ARPageProps) {
  const item = await getFurniture((await searchParams).id || "0f9db23a-0011-4bc5-8a90-1b4c54be2001");

  return (
    <main className="ar-page">
      <div className="section-header" style={{ marginBottom: 28 }}>
        <div>
          <span className="eyebrow">AR Session</span>
          <h1 className="section-title">
            Place the piece.
            <br />
            <em>Then inspect the fit.</em>
          </h1>
        </div>
        <p className="section-copy">
          This screen is wired for the real AR runtime, while still offering a native fallback so
          you can test the product flow before the final 8th Wall credentials are in place.
        </p>
      </div>

      <div className="ar-layout">
        <ARScene item={item} />

        <aside className="ar-sidebar">
          <span className="eyebrow">Selected Furniture</span>
          <h2 className="detail-name" style={{ fontSize: "3rem" }}>
            {item.name}
          </h2>
          <p className="detail-copy">{item.description}</p>
          <div className="spec-grid">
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
          <div className="detail-actions">
            <a className="button button-solid" href={`/preview?id=${item.id}`}>
              Generate Photo Preview
            </a>
            <a className="button button-outline" href={`/furniture/${item.id}`}>
              Back to Item Details
            </a>
          </div>
        </aside>
      </div>
    </main>
  );
}
