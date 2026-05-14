export default function RenderIndexPage() {
  return (
    <main className="section-shell">
      <div className="section-header">
        <div>
          <span className="eyebrow">Render Flow</span>
          <h1 className="section-title">
            Render jobs live at
            <br />
            <em>their own URL.</em>
          </h1>
        </div>
        <p className="section-copy">
          Start from a furniture page or the photo fallback flow, then the app will route you to a
          specific render job page automatically.
        </p>
      </div>
      <div className="detail-actions">
        <a className="button button-solid" href="/catalog">
          Browse Catalog
        </a>
        <a className="button button-outline" href="/">
          Back Home
        </a>
      </div>
    </main>
  );
}
