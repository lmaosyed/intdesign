import { CatalogSearchBar } from "@/components/CatalogSearchBar";
import { getCatalog } from "@/lib/api";

export default async function HomePage() {
  const catalog = await getCatalog();

  return (
    <main>
      <section className="hero-grid beta-hero">
        <div className="hero-copy hero-copy-compact">
          <span className="eyebrow">Phone-first furniture beta</span>
          <h1 className="hero-title">
            See it in your room.
            <br />
            <em>Before you buy it.</em>
          </h1>
          <p className="hero-subtitle">
            Search the beta catalog, open a piece on your phone, place it in AR, then generate a
            room preview image that stays closer to your lighting and layout.
          </p>
          <CatalogSearchBar buttonLabel="Search catalog" />
          <div className="hero-actions">
            <a href="/catalog" className="button button-solid">
              See in your room
            </a>
            <a href="/preview?id=0f9db23a-0011-4bc5-8a90-1b4c54be2001" className="button button-outline">
              Try AI room preview
            </a>
          </div>
          <div className="hero-mini-stats">
            <span>{catalog.total} beta pieces</span>
            <span>AR ready on supported phones</span>
            <span>AI preview fallback included</span>
          </div>
        </div>

        <div className="hero-visual beta-hero-visual">
          <div className="room-stage" />
          <div className="float-pill top">
            <span className="eyebrow">AR beta</span>
            <strong>Place full scale</strong>
            <span>Check width, depth, and flow before you commit.</span>
          </div>
          <div className="hero-furniture">
            <div className="hero-sofa" />
          </div>
          <div className="float-pill bottom">
            <span className="eyebrow">AI preview</span>
            <strong>Photo-first fallback</strong>
            <span>Upload a room shot when live AR is not ideal.</span>
          </div>
        </div>
      </section>

      <section className="section-shell about-shell" id="about">
        <div className="section-header">
          <div>
            <span className="eyebrow">About Us</span>
            <h2 className="section-title">
              We’re building a simpler way
              <br />
              <em>to test furniture at home.</em>
            </h2>
          </div>
          <p className="section-copy">
            RoomViz is an India-first beta that helps you shortlist furniture, place it in your
            room on phone, and create a stronger preview image before the buying step. We’re using
            a demo catalog first so the product experience is solid before we turn on affiliate
            programs and live merchant feeds.
          </p>
        </div>

        <div className="about-grid">
          <article className="step-card">
            <div className="step-number">01</div>
            <h3>Search fast</h3>
            <p>Start from a focused catalog instead of scrolling through too much homepage content.</p>
            <span className="step-tag">Search-led beta</span>
          </article>
          <article className="step-card">
            <div className="step-number">02</div>
            <h3>Use your phone</h3>
            <p>Open the chosen piece on mobile and test a furniture-shaped AR model in your space.</p>
            <span className="step-tag">AR on phone</span>
          </article>
          <article className="step-card">
            <div className="step-number">03</div>
            <h3>Render the room</h3>
            <p>Upload a room image to generate a more shareable preview while the live AI stack matures.</p>
            <span className="step-tag">AI fallback</span>
          </article>
        </div>
      </section>
    </main>
  );
}
