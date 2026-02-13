export async function submitLead(payload: any) {
  const base = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
  const res = await fetch(`${base}/api/leads/`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  if (!res.ok) { const d = await res.json().catch(()=>({})); throw new Error(d?.detail || "Failed to submit."); }
  return res.json();
}

export async function authedGet(path: string, sessionToken: string) {
  const base = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
  const res = await fetch(`${base}${path}`, { headers: { Authorization: `Bearer ${sessionToken}` } });
  if (!res.ok) {
    const d = await res.json().catch(()=>({}));
    throw new Error(d?.detail || `Request failed: ${res.status}`);
  }
  return res.json();
}

export async function authedPost(path: string, sessionToken: string) {
  const base = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
  const res = await fetch(`${base}${path}`, { method: "POST", headers: { Authorization: `Bearer ${sessionToken}` } });
  if (!res.ok) {
    const d = await res.json().catch(()=>({}));
    throw new Error(d?.detail || `Request failed: ${res.status}`);
  }
  return res.json();
}
