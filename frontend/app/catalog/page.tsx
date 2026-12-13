import { FurnitureCard } from "@/components/FurnitureCard";
import { CatalogSearchBar } from "@/components/CatalogSearchBar";
import { searchCatalog } from "@/lib/api";

const filters = [
  { label: "All", value: "" },
  { label: "Sofas", value: "sofa" },
  { label: "Beds", value: "bed" },
  { label: "Dining", value: "dining_table" },
  { label: "Wardrobes", value: "wardrobe" },
  { label: "Chairs", value: "chair" }
];

type CatalogPageProps = {
  searchParams: Promise<{ category?: string; q?: string }>;
};

export default async function CatalogPage({ searchParams }: CatalogPageProps) {
  const category = (await searchParams).category || undefined;
  const query = (await searchParams).q?.trim() || undefined;
  const catalog = await searchCatalog(category, query);

  return (
    <main className="section-shell">
      <div className="section-header">
        <div>
          <span className="eyebrow">Browse the Beta Catalog</span>
          <h1 className="section-title">
            Search the piece.
            <br />
            <em>Then test the fit.</em>
          </h1>
        </div>
        <p className="section-copy">
          This is the working catalog surface for the beta: search, filter, open on phone, launch
          AR, or generate the AI room preview fallback.
        </p>
      </div>

      <CatalogSearchBar defaultValue={query} buttonLabel="Search" />

      <div style={{ display: "flex", flexWrap: "wrap", gap: 10, marginBottom: 32 }}>
        {filters.map((filter) => {
          const active = (filter.value || undefined) === category;
          const href = new URLSearchParams();
          if (filter.value) href.set("category", filter.value);
          if (query) href.set("q", query);
          return (
            <a
              key={filter.label}
              href={href.size ? `/catalog?${href.toString()}` : "/catalog"}
              className={`button ${active ? "button-solid" : "button-outline"}`}
            >
              {filter.label}
            </a>
          );
        })}
      </div>

      <p className="catalog-summary">
        {catalog.total} piece{catalog.total === 1 ? "" : "s"} found
        {query ? ` for "${query}"` : ""}.
      </p>

      {catalog.items.length ? (
        <div className="catalog-grid">
          {catalog.items.map((item) => (
            <FurnitureCard key={item.id} item={item} />
          ))}
        </div>
      ) : (
        <div className="empty-state">
          <span className="eyebrow">No matches</span>
          <h2>Try another search or category.</h2>
          <p>Search by brand, category, or material like sofa, wardrobe, boucle, or sheesham.</p>
        </div>
      )}
    </main>
  );
}
