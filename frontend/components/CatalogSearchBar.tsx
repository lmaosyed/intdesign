type CatalogSearchBarProps = {
  defaultValue?: string;
  action?: string;
  buttonLabel?: string;
};

export function CatalogSearchBar({
  defaultValue = "",
  action = "/catalog",
  buttonLabel = "Search"
}: CatalogSearchBarProps) {
  return (
    <form action={action} className="catalog-search">
      <input
        type="search"
        name="q"
        defaultValue={defaultValue}
        placeholder="Search sofa, bed, dining table, chair..."
        aria-label="Search furniture"
      />
      <button className="button button-solid" type="submit">
        {buttonLabel}
      </button>
    </form>
  );
}
