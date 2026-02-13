"use client";
import React from "react";
import { Container } from "@/components/Container";
import { Button } from "@/components/Button";
import { submitLead } from "@/lib/api";
import { useRouter } from "next/navigation";

export default function Waitlist() {
  const router = useRouter();
  const [loading,setLoading]=React.useState(false);
  const [error,setError]=React.useState<string|null>(null);
  const [email,setEmail]=React.useState("");
  const [store,setStore]=React.useState("");

  async function onSubmit(e:React.FormEvent){
    e.preventDefault();
    setError(null); setLoading(true);
    try{
      await submitLead({email, store_url:store, revenue_band:"10_50k", primary_concern:"payouts", message:""});
      router.push("/thanks");
    }catch(err:any){ setError(err?.message || "Failed"); }
    finally{ setLoading(false); }
  }

  return (
    <Container>
      <h1 style={{ fontSize: 34 }}>Join the waitlist</h1>
      <form onSubmit={onSubmit} style={{ display:"grid", gap:12, maxWidth:520, marginTop: 12 }}>
        <input required value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@company.com" style={inputStyle()} />
        <input value={store} onChange={e=>setStore(e.target.value)} placeholder="yourstore.myshopify.com" style={inputStyle()} />
        {error && <div style={{ padding:12, borderRadius:12, border:"1px solid rgba(255,120,120,0.4)" }}>{error}</div>}
        <Button type="submit" disabled={loading}>{loading ? "Submitting..." : "Request access"}</Button>
      </form>
    </Container>
  );
}
function inputStyle():React.CSSProperties{
  return { padding:"10px 12px", borderRadius:12, border:"1px solid rgba(255,255,255,0.14)", background:"rgba(255,255,255,0.06)", color:"white", outline:"none" };
}
