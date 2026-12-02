const capabilities = [
  {
    number: "01",
    title: "Decision Ledger",
    description: "Preserve decisions, rationale, ownership, revisions, and supporting evidence.",
    status: "MVP foundation",
  },
  {
    number: "02",
    title: "Business Relationship Graph",
    description: "Connect objectives, decisions, commitments, teams, dependencies, risks, and outcomes.",
    status: "Planned",
  },
  {
    number: "03",
    title: "Dependency & Risk Radar",
    description: "Surface explainable operational risks using transparent rules and traceable inputs.",
    status: "Planned",
  },
];

export default function Home() {
  return (
    <main className="shell">
      <nav className="topbar">
        <a className="brand" href="/">OPSMIND<span> / OPEN SOURCE</span></a>
        <a className="github-link" href="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence">
          GitHub ↗
        </a>
      </nav>

      <section className="hero">
        <p className="eyebrow">ENTERPRISE OPERATIONAL INTELLIGENCE</p>
        <h1>Connect decisions<br /><em>to outcomes.</em></h1>
        <p className="intro">
          An open-source intelligence layer for understanding what is happening across
          an organization, why it is happening, and whether decisions produce the intended results.
        </p>
        <div className="hero-actions">
          <a className="primary" href="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence">Explore the repository</a>
          <a className="secondary" href="http://localhost:8000/docs">API documentation</a>
        </div>
        <div className="notice"><span /> Early foundation release · Not production-ready</div>
      </section>

      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">THE PRODUCT THESIS</p>
          <h2>Operational context is fragmented.<br />The decision chain should not be.</h2>
        </div>
        <div className="capabilities">
          {capabilities.map((item) => (
            <article className="capability" key={item.number}>
              <div className="cap-number">{item.number}</div>
              <div>
                <p className="cap-status">{item.status}</p>
                <h3>{item.title}</h3>
                <p>{item.description}</p>
              </div>
              <span className="arrow">↗</span>
            </article>
          ))}
        </div>
      </section>

      <footer>
        <span>OPSMIND · Decision-to-Outcome Intelligence</span>
        <span>Evidence first. Human in control.</span>
      </footer>
    </main>
  );
}
