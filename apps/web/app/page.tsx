"use client";

import { FormEvent, useCallback, useEffect, useState } from "react";

const API_URL = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000").replace(/\/$/, "");

type Decision = {
  id: string;
  title: string;
  summary: string | null;
  rationale: string;
  expected_outcome: string | null;
  status: string;
  owner_name: string;
  department: string | null;
  current_revision: number;
  created_at: string;
  updated_at: string;
};

type DecisionDetail = Decision & {
  revisions: Array<{ id: string; revision_number: number; change_note: string | null; changed_by: string; created_at: string }>;
  evidence_items: Array<{ id: string; title: string; evidence_type: string; source_uri: string | null; note: string | null; created_at: string }>;
  commitments: Array<{ id: string; title: string; owner_name: string; department: string | null; due_at: string | null; status: string }>;
};

type DecisionList = { items: Decision[]; total: number; page: number; page_size: number };

export default function Home() {
  const [decisions, setDecisions] = useState<Decision[]>([]);
  const [selected, setSelected] = useState<DecisionDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  const [rationale, setRationale] = useState("");
  const [owner, setOwner] = useState("");
  const [department, setDepartment] = useState("Marketing");
  const [expectedOutcome, setExpectedOutcome] = useState("");
  const [evidenceTitle, setEvidenceTitle] = useState("");
  const [evidenceUri, setEvidenceUri] = useState("");
  const [commitmentTitle, setCommitmentTitle] = useState("");
  const [commitmentOwner, setCommitmentOwner] = useState("");

  const loadDecisions = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const response = await fetch(`${API_URL}/api/v1/decisions?page=1&page_size=50`, { cache: "no-store" });
      if (!response.ok) throw new Error(`API returned ${response.status}`);
      const data: DecisionList = await response.json();
      setDecisions(data.items);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not load decisions");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { void loadDecisions(); }, [loadDecisions]);

  async function openDecision(id: string) {
    setError("");
    try {
      const response = await fetch(`${API_URL}/api/v1/decisions/${id}`, { cache: "no-store" });
      if (!response.ok) throw new Error(`Could not load decision (${response.status})`);
      setSelected(await response.json());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not load decision");
    }
  }

  async function createDecision(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaving(true);
    setError("");
    try {
      const response = await fetch(`${API_URL}/api/v1/decisions`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title, rationale, owner_name: owner, department, expected_outcome: expectedOutcome || null,
          status: "proposed",
        }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || `Could not create decision (${response.status})`);
      setTitle(""); setRationale(""); setOwner(""); setExpectedOutcome("");
      await loadDecisions();
      await openDecision(data.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not create decision");
    } finally {
      setSaving(false);
    }
  }

  async function addEvidence(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!selected) return;
    setSaving(true); setError("");
    try {
      const response = await fetch(`${API_URL}/api/v1/decisions/${selected.id}/evidence`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: evidenceTitle, source_uri: evidenceUri || null, evidence_type: "document" }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Could not add evidence");
      setEvidenceTitle(""); setEvidenceUri("");
      await openDecision(selected.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add evidence");
    } finally { setSaving(false); }
  }

  async function addCommitment(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!selected) return;
    setSaving(true); setError("");
    try {
      const response = await fetch(`${API_URL}/api/v1/decisions/${selected.id}/commitments`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: commitmentTitle, owner_name: commitmentOwner }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Could not add commitment");
      setCommitmentTitle(""); setCommitmentOwner("");
      await openDecision(selected.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add commitment");
    } finally { setSaving(false); }
  }

  return (
    <main className="app-shell">
      <header className="app-header">
        <a className="app-brand" href="/">OPSMIND <span>DECISION LEDGER</span></a>
        <div className="header-right"><span className="connection-dot" /> Local MVP <a href="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence">GitHub ↗</a></div>
      </header>

      <section className="page-intro">
        <div>
          <p className="eyebrow">OPERATIONAL INTELLIGENCE / MODULE 01</p>
          <h1>Decision <em>Ledger</em></h1>
          <p className="page-subtitle">Record the why, preserve the evidence, and connect every decision to the work it creates.</p>
        </div>
        <div className="summary-card"><span>RECORDED DECISIONS</span><strong>{decisions.length}</strong><small>In this local workspace</small></div>
      </section>

      <div className="dev-warning"><strong>Development mode:</strong> this MVP has no authentication or role-based access control. Use synthetic data only and keep it on localhost.</div>
      {error && <div className="error-banner" role="alert">{error}</div>}

      <section className="workspace-grid">
        <div className="panel create-panel">
          <div className="panel-heading"><div><p className="eyebrow">CAPTURE A DECISION</p><h2>New decision</h2></div><span className="step-chip">01 / RECORD</span></div>
          <form onSubmit={createDecision} className="stack-form">
            <label>Decision title<input required minLength={3} maxLength={200} value={title} onChange={e=>setTitle(e.target.value)} placeholder="e.g. Approve distributor campaign" /></label>
            <label>Rationale<textarea required minLength={3} maxLength={10000} rows={4} value={rationale} onChange={e=>setRationale(e.target.value)} placeholder="Why is this decision being made? Include context and alternatives considered." /></label>
            <div className="form-row">
              <label>Decision owner<input required minLength={2} value={owner} onChange={e=>setOwner(e.target.value)} placeholder="Owner name" /></label>
              <label>Department<select value={department} onChange={e=>setDepartment(e.target.value)}><option>Marketing</option><option>Sales</option><option>Administration</option><option>Operations</option><option>Finance</option><option>Human Resources</option><option>Executive</option><option>Other</option></select></label>
            </div>
            <label>Expected outcome <span className="optional">OPTIONAL</span><textarea rows={2} maxLength={5000} value={expectedOutcome} onChange={e=>setExpectedOutcome(e.target.value)} placeholder="What should be different when this succeeds?" /></label>
            <button className="primary-button" disabled={saving}>{saving ? "Saving…" : "Create decision"} <span>→</span></button>
          </form>
        </div>

        <div className="panel list-panel">
          <div className="panel-heading"><div><p className="eyebrow">DECISION REGISTER</p><h2>Recent decisions</h2></div><button className="ghost-button" onClick={()=>void loadDecisions()} disabled={loading}>↻ Refresh</button></div>
          {loading ? <div className="empty-state">Loading decision records…</div> : decisions.length === 0 ? <div className="empty-state"><div className="empty-icon">◇</div><strong>No decisions yet</strong><p>Create the first decision to begin building its traceable history.</p></div> : (
            <div className="decision-list">
              {decisions.map(item=>(
                <button className={selected?.id===item.id ? "decision-row selected" : "decision-row"} key={item.id} onClick={()=>void openDecision(item.id)}>
                  <div className="decision-row-top"><span className={`status status-${item.status}`}>{item.status.replace("_"," ")}</span><span className="revision-tag">v{item.current_revision}</span></div>
                  <strong>{item.title}</strong>
                  <p>{item.department || "Unassigned"} · Owner: {item.owner_name}</p>
                  <small>{new Date(item.updated_at).toLocaleString()}</small>
                </button>
              ))}
            </div>
          )}
        </div>
      </section>

      {selected && (
        <section className="panel detail-panel">
          <div className="panel-heading"><div><p className="eyebrow">TRACEABLE RECORD / {selected.id.slice(0,8)}</p><h2>{selected.title}</h2></div><button className="ghost-button" onClick={()=>setSelected(null)}>Close detail ×</button></div>
          <div className="detail-grid">
            <div>
              <div className="detail-block"><span className="detail-label">RATIONALE</span><p>{selected.rationale}</p></div>
              <div className="detail-block"><span className="detail-label">EXPECTED OUTCOME</span><p>{selected.expected_outcome || "Not specified yet."}</p></div>
              <div className="detail-block"><span className="detail-label">OWNERSHIP</span><p>{selected.owner_name} · {selected.department || "No department"}</p></div>
            </div>
            <div>
              <div className="detail-block"><span className="detail-label">REVISION HISTORY · {selected.revisions.length}</span>
                {selected.revisions.map(rev=><div className="history-item" key={rev.id}><strong>Revision {rev.revision_number}</strong><span>{rev.change_note || "Updated"} · {rev.changed_by}</span></div>)}
              </div>
              <div className="detail-block"><span className="detail-label">EVIDENCE · {selected.evidence_items.length}</span>
                {selected.evidence_items.map(item=><div className="linked-item" key={item.id}><strong>{item.title}</strong>{item.source_uri && <a href={item.source_uri} target="_blank" rel="noreferrer">Open source ↗</a>}</div>)}
                <form className="inline-form" onSubmit={addEvidence}><input required value={evidenceTitle} onChange={e=>setEvidenceTitle(e.target.value)} placeholder="Evidence title" /><input value={evidenceUri} onChange={e=>setEvidenceUri(e.target.value)} placeholder="Source URL (optional)" /><button disabled={saving}>+ Add evidence</button></form>
              </div>
              <div className="detail-block"><span className="detail-label">COMMITMENTS · {selected.commitments.length}</span>
                {selected.commitments.map(item=><div className="linked-item" key={item.id}><strong>{item.title}</strong><span>{item.owner_name} · {item.status}</span></div>)}
                <form className="inline-form" onSubmit={addCommitment}><input required value={commitmentTitle} onChange={e=>setCommitmentTitle(e.target.value)} placeholder="Commitment / next action" /><input required value={commitmentOwner} onChange={e=>setCommitmentOwner(e.target.value)} placeholder="Owner" /><button disabled={saving}>+ Add commitment</button></form>
              </div>
            </div>
          </div>
        </section>
      )}

      <footer className="app-footer"><span>OPSMIND · Evidence first. Human in control.</span><span>Decision Ledger MVP 0.1</span></footer>
    </main>
  );
}
