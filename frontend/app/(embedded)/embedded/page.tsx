"use client";

import React from "react";
import { authedGet, authedPost } from "@/lib/api";

type Metrics = any;

type Tone = "good" | "warn" | "bad" | "neutral";

function toneFromRisk(risk: string): Tone {
  const r = (risk || "").toLowerCase();
  if (r.includes("high") || r.includes("danger") || r.includes("bad")) return "bad";
  if (r.includes("med") || r.includes("warning") || r.includes("elev")) return "warn";
  if (r.includes("low") || r.includes("good")) return "good";
  return "neutral";
}

function toneFromConfidence(conf: string): Tone {
  const c = (conf || "").toLowerCase();
  if (c.includes("low")) return "bad";
  if (c.includes("med")) return "warn";
  if (c.includes("high")) return "good";
  return "neutral";
}

function toneColors(tone: Tone) {
  switch (tone) {
    case "good":
      return {
        bg: "rgba(16,185,129,0.10)",
        border: "rgba(16,185,129,0.22)",
        text: "#065f46",
        dot: "#10b981",
        chipBg: "rgba(16,185,129,0.12)",
      };
    case "warn":
      return {
        bg: "rgba(245,158,11,0.12)",
        border: "rgba(245,158,11,0.28)",
        text: "#92400e",
        dot: "#f59e0b",
        chipBg: "rgba(245,158,11,0.12)",
      };
    case "bad":
      return {
        bg: "rgba(239,68,68,0.10)",
        border: "rgba(239,68,68,0.24)",
        text: "#7f1d1d",
        dot: "#ef4444",
        chipBg: "rgba(239,68,68,0.12)",
      };
    default:
      return {
        bg: "rgba(107,114,128,0.10)",
        border: "rgba(107,114,128,0.22)",
        text: "#374151",
        dot: "#6b7280",
        chipBg: "rgba(107,114,128,0.10)",
      };
  }
}

function formatPct(x: number) {
  if (!isFinite(x)) return "—";
  return `${(x * 100).toFixed(1)}%`;
}

function formatNum(x: any) {
  const n = Number(x);
  if (!isFinite(n)) return "—";
  return n.toLocaleString();
}

function Button({
  children,
  onClick,
  disabled,
  variant = "primary",
}: {
  children: React.ReactNode;
  onClick?: () => void;
  disabled?: boolean;
  variant?: "primary" | "ghost" | "danger";
}) {
  const styles =
    variant === "primary"
      ? {
          background: "linear-gradient(135deg, #16a34a, #22c55e)",
          color: "#ffffff",
          border: "1px solid rgba(22,163,74,0.20)",
          boxShadow: "0 12px 26px rgba(34,197,94,0.25)",
        }
      : variant === "danger"
      ? {
          background: "#ffffff",
          color: "#7f1d1d",
          border: "1px solid rgba(239,68,68,0.30)",
          boxShadow: "0 10px 20px rgba(239,68,68,0.10)",
        }
      : {
          background: "rgba(255,255,255,0.75)",
          color: "#111827",
          border: "1px solid rgba(17,24,39,0.08)",
          boxShadow: "0 10px 20px rgba(0,0,0,0.06)",
        };

  return (
    <button
      onClick={onClick}
      disabled={disabled}
      style={{
        borderRadius: 14,
        padding: "10px 14px",
        fontWeight: 700,
        cursor: disabled ? "not-allowed" : "pointer",
        transition: "transform 120ms ease, box-shadow 120ms ease",
        ...styles,
        opacity: disabled ? 0.65 : 1,
      }}
      onMouseDown={(e) => {
        // tiny press effect
        (e.currentTarget as HTMLButtonElement).style.transform = "translateY(1px)";
      }}
      onMouseUp={(e) => {
        (e.currentTarget as HTMLButtonElement).style.transform = "translateY(0px)";
      }}
    >
      {children}
    </button>
  );
}

function Chip({ label, tone }: { label: string; tone: Tone }) {
  const c = toneColors(tone);
  return (
    <span
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: 8,
        padding: "6px 10px",
        borderRadius: 999,
        background: c.chipBg,
        border: `1px solid ${c.border}`,
        color: c.text,
        fontSize: 12,
        fontWeight: 700,
      }}
    >
      <span
        style={{
          width: 8,
          height: 8,
          borderRadius: 99,
          background: c.dot,
          boxShadow: "0 0 0 3px rgba(255,255,255,0.9)",
        }}
      />
      {label}
    </span>
  );
}

function Card({ title, subtitle, children }: { title: string; subtitle?: string; children: React.ReactNode }) {
  return (
    <div
      style={{
        borderRadius: 18,
        background: "rgba(255,255,255,0.92)",
        padding: 18,
        border: "1px solid rgba(17,24,39,0.06)",
        boxShadow: "0 16px 38px rgba(0,0,0,0.06)",
        backdropFilter: "blur(8px)",
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", gap: 12, alignItems: "flex-start" }}>
        <div style={{ display: "grid", gap: 4 }}>
          <div style={{ fontSize: 13, fontWeight: 800, color: "#111827" }}>{title}</div>
          {subtitle ? <div style={{ fontSize: 12, color: "#6b7280" }}>{subtitle}</div> : null}
        </div>
      </div>
      <div style={{ marginTop: 12 }}>{children}</div>
    </div>
  );
}

function Stat({
  label,
  value,
  hint,
  tone = "neutral",
}: {
  label: string;
  value: React.ReactNode;
  hint?: string;
  tone?: Tone;
}) {
  const c = toneColors(tone);
  return (
    <div
      style={{
        borderRadius: 16,
        background: "rgba(249,250,251,0.9)",
        border: "1px solid rgba(17,24,39,0.06)",
        padding: 14,
        display: "grid",
        gap: 6,
      }}
    >
      <div style={{ fontSize: 12, color: "#6b7280", display: "flex", justifyContent: "space-between" }}>
        <span>{label}</span>
        <span
          style={{
            width: 8,
            height: 8,
            borderRadius: 99,
            background: c.dot,
            alignSelf: "center",
          }}
        />
      </div>
      <div style={{ fontSize: 26, fontWeight: 900, letterSpacing: "-0.03em", color: "#111827" }}>{value}</div>
      {hint ? <div style={{ fontSize: 12, color: "#6b7280" }}>{hint}</div> : null}
    </div>
  );
}

function Meter({ value, tone }: { value: number; tone: Tone }) {
  const c = toneColors(tone);
  const pct = Math.max(0, Math.min(100, value));
  return (
    <div style={{ display: "grid", gap: 8 }}>
      <div
        style={{
          height: 10,
          borderRadius: 999,
          background: "rgba(17,24,39,0.08)",
          overflow: "hidden",
          border: "1px solid rgba(17,24,39,0.08)",
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${pct}%`,
            background:
              tone === "good"
                ? "linear-gradient(90deg, #22c55e, #16a34a)"
                : tone === "warn"
                ? "linear-gradient(90deg, #f59e0b, #fbbf24)"
                : tone === "bad"
                ? "linear-gradient(90deg, #ef4444, #f97316)"
                : "linear-gradient(90deg, #9ca3af, #6b7280)",
          }}
        />
      </div>
      <div style={{ fontSize: 12, color: c.text, fontWeight: 800 }}>
        Risk meter: <span style={{ color: "#111827" }}>{pct.toFixed(0)}%</span>
      </div>
    </div>
  );
}

export default function Embedded() {
  // ✅ hydration-safe shop reading
  const [shop, setShop] = React.useState<string | null>(null);

  const apiBase = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

  const [token, setToken] = React.useState("");
  const [metrics, setMetrics] = React.useState<Metrics | null>(null);
  const [error, setError] = React.useState<string | null>(null);
  const [busy, setBusy] = React.useState(false);
  const [lastSync, setLastSync] = React.useState<string | null>(null);

  React.useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    setShop(params.get("shop"));
  }, []);

  async function getDevToken() {
    if (!shop) throw new Error("Missing ?shop=yourstore.myshopify.com");
    const res = await fetch(`${apiBase}/shopify/dev-session?shop=${encodeURIComponent(shop)}`);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data?.detail || `Dev token failed (${res.status})`);
    if (!data?.token) throw new Error("Dev token missing `token` field");
    setToken(data.token);
    return data.token as string;
  }

  async function refresh(sessionToken: string) {
    try {
      const m = await authedGet("/api/app/metrics/latest", sessionToken);
      setMetrics(m);
    } catch (err: any) {
      // retry once with a fresh token
      const newToken = await getDevToken();
      const m = await authedGet("/api/app/metrics/latest", newToken);
      setMetrics(m);
    }
  }

  async function load() {
    setBusy(true);
    setError(null);
    try {
      const t = token || (await getDevToken());
      await refresh(t);
    } catch (e: any) {
      setError(e.message || "Failed to load");
    } finally {
      setBusy(false);
    }
  }

  async function runSync() {
    setBusy(true);
    setError(null);
    try {
      let t = token || (await getDevToken());

      try {
        await authedPost("/api/app/sync/start", t);
      } catch (err: any) {
        // token expired between load and click → refresh + retry once
        if (String(err?.message || "").toLowerCase().includes("invalid session")) {
          t = await getDevToken();
          await authedPost("/api/app/sync/start", t);
        } else {
          throw err;
        }
      }

      setLastSync(new Date().toISOString());
      await refresh(t);
    } catch (e: any) {
      setError(e.message || "Sync failed");
    } finally {
      setBusy(false);
    }
  }

  React.useEffect(() => {
    if (shop) load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [shop]);

  if (!shop) {
    return (
      <div style={{ padding: 40, fontFamily: "system-ui", color: "#111827" }}>
        Loading…
      </div>
    );
  }

  const riskScore = metrics?.risk?.risk_score || "—";
  const confidence = metrics?.risk?.payout_confidence || "—";
  const riskTone = toneFromRisk(riskScore);
  const confTone = toneFromConfidence(confidence);

  // A simple “meter” from your labels (until we add numeric score later)
  const riskMeter =
    riskTone === "good" ? 18 : riskTone === "warn" ? 55 : riskTone === "bad" ? 85 : 35;

  const orders7d = metrics?.counts?.orders_7d ?? 0;
  const orders60d = metrics?.counts?.orders_60d ?? 0;
  const refundRate7d = metrics?.rates?.refund_rate_7d ?? 0;
  const noTracking7d = metrics?.rates?.no_tracking_rate_7d ?? 0;
  const topCountry = metrics?.concentration?.top_country || "—";
  const topShare7d = metrics?.concentration?.top_country_share_7d ?? 0;

  const refundTone: Tone = refundRate7d >= 0.08 ? "bad" : refundRate7d >= 0.03 ? "warn" : "good";
  const trackingTone: Tone = noTracking7d >= 0.25 ? "bad" : noTracking7d >= 0.10 ? "warn" : "good";
  const concentrationTone: Tone = topShare7d >= 0.70 ? "bad" : topShare7d >= 0.45 ? "warn" : "good";

  const lastSyncLabel = lastSync ? new Date(lastSync).toLocaleString() : "—";
  const windowSince = metrics?.window?.since_7d ? new Date(metrics.window.since_7d).toLocaleString() : "—";

  return (
    <div
      style={{
        minHeight: "100vh",
        padding: 24,
        fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial",
        background:
          "radial-gradient(1200px 700px at 0% 0%, rgba(34,197,94,0.18), transparent 55%), radial-gradient(900px 600px at 100% 0%, rgba(16,185,129,0.14), transparent 52%), linear-gradient(180deg, #f0fdf4 0%, #ffffff 50%, #ffffff 100%)",
      }}
    >
      <div style={{ maxWidth: 1120, margin: "0 auto", display: "grid", gap: 16 }}>
        {/* Top bar: half green → white gradient */}
        <div
          style={{
            borderRadius: 22,
            padding: 18,
            border: "1px solid rgba(17,24,39,0.08)",
            background:
              "linear-gradient(90deg, rgba(22,163,74,0.95) 0%, rgba(34,197,94,0.55) 45%, rgba(255,255,255,0.92) 78%, rgba(255,255,255,0.92) 100%)",
            boxShadow: "0 22px 50px rgba(16,185,129,0.18)",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            gap: 12,
            flexWrap: "wrap",
          }}
        >
          <div style={{ display: "grid", gap: 6 }}>
            <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
              <div style={{ fontSize: 20, fontWeight: 1000, letterSpacing: "-0.03em", color: "#ffffff" }}>
                Payout Health
              </div>
              <div
                style={{
                  padding: "5px 10px",
                  borderRadius: 999,
                  background: "rgba(255,255,255,0.22)",
                  border: "1px solid rgba(255,255,255,0.22)",
                  color: "#ffffff",
                  fontSize: 12,
                  fontWeight: 800,
                }}
              >
                Dev MVP
              </div>
            </div>

            <div style={{ fontSize: 13, color: "rgba(255,255,255,0.92)", fontWeight: 650 }}>
              Connected shop: <span style={{ fontWeight: 900 }}>{shop}</span>
            </div>

            <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 4 }}>
              <Chip label={`Risk: ${String(riskScore).toUpperCase()}`} tone={riskTone} />
              <Chip label={`Confidence: ${String(confidence).toUpperCase()}`} tone={confTone} />
              <span
                style={{
                  display: "inline-flex",
                  alignItems: "center",
                  gap: 8,
                  padding: "6px 10px",
                  borderRadius: 999,
                  background: "rgba(255,255,255,0.20)",
                  border: "1px solid rgba(255,255,255,0.20)",
                  color: "#ffffff",
                  fontSize: 12,
                  fontWeight: 800,
                }}
              >
                Last sync: {lastSyncLabel}
              </span>
            </div>
          </div>

          <div style={{ display: "flex", gap: 10, alignItems: "center", flexWrap: "wrap" }}>
            <Button onClick={load} disabled={busy} variant="ghost">
              {busy ? "Working…" : "Reload"}
            </Button>
            <Button onClick={runSync} disabled={busy} variant="primary">
              {busy ? "Syncing…" : "Sync last 60 days"}
            </Button>
            <Button
              onClick={() => window.open(`https://${shop}/admin`, "_blank")}
              disabled={false}
              variant="ghost"
            >
              Open Admin
            </Button>
          </div>
        </div>

        {/* Error */}
        {error && (
          <div
            style={{
              borderRadius: 16,
              border: "1px solid rgba(239,68,68,0.22)",
              background: "rgba(239,68,68,0.08)",
              padding: 14,
              color: "#7f1d1d",
              fontWeight: 650,
            }}
          >
            {error}
          </div>
        )}

        {/* Main grid */}
        <div style={{ display: "grid", gridTemplateColumns: "repeat(12, 1fr)", gap: 14 }}>
          {/* Overview */}
          <div style={{ gridColumn: "span 5" }}>
            <Card
              title="Payout confidence overview"
              subtitle={`Window starts: ${windowSince}`}
            >
              <div style={{ display: "grid", gap: 12 }}>
                <Meter value={riskMeter} tone={riskTone} />

                <div
                  style={{
                    borderRadius: 16,
                    padding: 14,
                    background: "rgba(249,250,251,0.95)",
                    border: "1px solid rgba(17,24,39,0.06)",
                  }}
                >
                  <div style={{ fontSize: 12, color: "#6b7280", fontWeight: 700, marginBottom: 6 }}>
                    What this means
                  </div>
                  <div style={{ color: "#111827", fontSize: 13, lineHeight: 1.45 }}>
                    {riskTone === "good"
                      ? "You look stable right now. Keep tracking refunds, fulfillment timing, and tracking coverage."
                      : riskTone === "warn"
                      ? "Early risk signals detected. Fix the top drivers this week to protect payout confidence."
                      : riskTone === "bad"
                      ? "High risk. Reduce refund velocity and improve fulfillment/tracking immediately."
                      : "We need more data. Run Sync to compute signals."}
                  </div>
                </div>

                <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 12 }}>
                  <Stat label="Orders (7d)" value={formatNum(orders7d)} tone={orders7d === 0 ? "neutral" : "good"} />
                  <Stat label="Orders (60d)" value={formatNum(orders60d)} tone={orders60d === 0 ? "neutral" : "good"} />
                </div>
              </div>
            </Card>
          </div>

          {/* Health checks */}
          <div style={{ gridColumn: "span 7" }}>
            <Card title="Health checks" subtitle="Signals that commonly correlate with payout interventions">
              <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 12 }}>
                <Stat
                  label="Refund rate (7d)"
                  value={formatPct(refundRate7d)}
                  hint={refundTone === "bad" ? "High: reduce refunds + tighten policy" : refundTone === "warn" ? "Watch: trending up" : "Healthy"}
                  tone={refundTone}
                />
                <Stat
                  label="Missing tracking (7d)"
                  value={formatPct(noTracking7d)}
                  hint={trackingTone === "bad" ? "High: add tracking + fulfill faster" : trackingTone === "warn" ? "Needs attention" : "Healthy"}
                  tone={trackingTone}
                />
                <Stat
                  label="Top country share (7d)"
                  value={formatPct(topShare7d)}
                  hint={concentrationTone === "bad" ? "Very concentrated" : concentrationTone === "warn" ? "Moderately concentrated" : "Balanced"}
                  tone={concentrationTone}
                />
              </div>

              <div style={{ height: 12 }} />

              <div
                style={{
                  borderRadius: 16,
                  padding: 14,
                  background: "rgba(249,250,251,0.95)",
                  border: "1px solid rgba(17,24,39,0.06)",
                  display: "flex",
                  justifyContent: "space-between",
                  gap: 12,
                  flexWrap: "wrap",
                  alignItems: "center",
                }}
              >
                <div style={{ display: "grid", gap: 4 }}>
                  <div style={{ fontSize: 12, color: "#6b7280", fontWeight: 700 }}>Top country</div>
                  <div style={{ fontSize: 16, fontWeight: 900, color: "#111827" }}>{topCountry}</div>
                </div>

                <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
                  <Chip label="Refund velocity" tone={refundTone} />
                  <Chip label="Fulfillment proof" tone={trackingTone} />
                  <Chip label="Geo concentration" tone={concentrationTone} />
                </div>
              </div>
            </Card>
          </div>

          {/* Highlights */}
          <div style={{ gridColumn: "span 12" }}>
            <Card title="Highlights" subtitle="What changed and what matters most">
              <div style={{ display: "grid", gap: 10 }}>
                {(metrics?.highlights || []).length ? (
                  (metrics?.highlights || []).map((h: any, i: number) => (
                    <div
                      key={i}
                      style={{
                        display: "flex",
                        justifyContent: "space-between",
                        gap: 12,
                        padding: "12px 14px",
                        borderRadius: 14,
                        background: "rgba(249,250,251,0.95)",
                        border: "1px solid rgba(17,24,39,0.06)",
                      }}
                    >
                      <div style={{ fontWeight: 900, color: "#111827" }}>{h.title}</div>
                      <div style={{ color: "#374151", fontWeight: 650 }}>{h.detail}</div>
                    </div>
                  ))
                ) : (
                  <div style={{ color: "#6b7280" }}>No highlights yet — Sync to generate.</div>
                )}
              </div>

              {!!(metrics?.risk?.reasons || []).length && (
                <>
                  <div style={{ height: 12 }} />
                  <div style={{ fontSize: 13, fontWeight: 900, color: "#111827", marginBottom: 8 }}>
                    Risk drivers (why this score)
                  </div>
                  <div style={{ display: "grid", gap: 8 }}>
                    {metrics.risk.reasons.map((r: string, idx: number) => (
                      <div
                        key={idx}
                        style={{
                          borderRadius: 14,
                          padding: "10px 12px",
                          background: "rgba(255,255,255,0.9)",
                          border: "1px solid rgba(17,24,39,0.06)",
                          color: "#111827",
                          display: "flex",
                          justifyContent: "space-between",
                          gap: 12,
                        }}
                      >
                        <span style={{ fontWeight: 700 }}>{r}</span>
                        <span style={{ color: "#6b7280", fontSize: 12, fontWeight: 700 }}>
                          actionable
                        </span>
                      </div>
                    ))}
                  </div>
                </>
              )}

              <div style={{ height: 12 }} />

              <div
                style={{
                  borderRadius: 16,
                  padding: 14,
                  background:
                    "linear-gradient(180deg, rgba(34,197,94,0.10), rgba(255,255,255,0.85))",
                  border: "1px solid rgba(17,24,39,0.06)",
                  display: "flex",
                  justifyContent: "space-between",
                  gap: 12,
                  flexWrap: "wrap",
                  alignItems: "center",
                }}
              >
                <div style={{ display: "grid", gap: 4 }}>
                  <div style={{ fontSize: 12, color: "#6b7280", fontWeight: 800 }}>Recommended next step</div>
                  <div style={{ fontSize: 14, fontWeight: 900, color: "#111827" }}>
                    {riskTone === "bad"
                      ? "Reduce refunds + ensure tracking for every fulfillment."
                      : riskTone === "warn"
                      ? "Monitor refunds and fix missing tracking this week."
                      : "Keep stable — sync weekly and watch trends."}
                  </div>
                </div>
                <Button onClick={runSync} disabled={busy} variant={riskTone === "bad" ? "danger" : "primary"}>
                  {busy ? "Working…" : "Recompute signals"}
                </Button>
              </div>
            </Card>
          </div>

          <div style={{ gridColumn: "span 12", fontSize: 12, color: "#6b7280" }}>
            Dev mode dashboard (no App Bridge/Polaris). This UI is safe for demos and sales calls. Next step is swapping to Shopify embedded UI once npm registry issues are resolved.
          </div>
        </div>
      </div>
    </div>
  );
}
