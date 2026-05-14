export default function LoginPage() {
  return (
    <main className="section-shell auth-shell">
      <div className="auth-card">
        <span className="eyebrow">Login</span>
        <h1 className="section-title">
          Welcome back.
          <br />
          <em>Beta access.</em>
        </h1>
        <p className="section-copy auth-copy">
          This beta build is still running with demo authentication. The live version will wire
          these actions to real user accounts once the public site is deployed.
        </p>
        <div className="auth-form">
          <input type="email" placeholder="Email address" />
          <input type="password" placeholder="Password" />
          <button type="button" className="button button-solid">
            Continue
          </button>
        </div>
      </div>
    </main>
  );
}
