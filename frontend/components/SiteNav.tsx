export function SiteNav() {
  return (
    <nav className="site-nav">
      <a className="site-logo" href="/">
        Room<span>Viz</span>
      </a>
      <div className="site-links">
        <a href="/catalog">Catalog</a>
        <a href="/#about">About</a>
      </div>
      <div className="nav-actions">
        <a className="button button-outline nav-button" href="/login">
          Login
        </a>
        <a className="button button-solid nav-button" href="/signup">
          Sign Up
        </a>
      </div>
    </nav>
  );
}
