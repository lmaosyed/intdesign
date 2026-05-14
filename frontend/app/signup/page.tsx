export default function SignupPage() {
  return (
    <main className="section-shell auth-shell">
      <div className="auth-card">
        <span className="eyebrow">Sign Up</span>
        <h1 className="section-title">
          Join the beta.
          <br />
          <em>Save your rooms later.</em>
        </h1>
        <p className="section-copy auth-copy">
          We’re keeping sign-up simple for now so the product demo can stay focused on phone AR and
          room previews. Account storage comes in the hosted version.
        </p>
        <div className="auth-form">
          <input type="text" placeholder="Full name" />
          <input type="email" placeholder="Email address" />
          <input type="password" placeholder="Create password" />
          <button type="button" className="button button-solid">
            Create account
          </button>
        </div>
      </div>
    </main>
  );
}
