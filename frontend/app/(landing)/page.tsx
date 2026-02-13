import Link from "next/link";
import { Container } from "@/components/Container";
import { Button } from "@/components/Button";

export default function Home() {
  return (
    <Container>
      <header style={{ display:"flex", justifyContent:"space-between", alignItems:"center" }}>
        <div style={{ fontWeight: 900 }}>Payout Health</div>
        <nav style={{ display:"flex", gap:12 }}>
          <Link href="/waitlist" style={{ color:"rgba(255,255,255,0.8)", textDecoration:"none" }}>Join waitlist</Link>
        </nav>
      </header>

      <main style={{ marginTop: 56 }}>
        <h1 style={{ fontSize: 44, letterSpacing:"-0.03em", margin: 0 }}>
          Know what changed. Know what to do.
        </h1>
        <p style={{ marginTop: 14, maxWidth: 760, color:"rgba(255,255,255,0.75)", lineHeight:1.6 }}>
          Embedded Shopify app that syncs your last 60 days of orders + refunds and computes
          simple payout-risk signals (refund velocity, tracking coverage, concentration).
        </p>

        <div style={{ marginTop: 18, display:"flex", gap:12, flexWrap:"wrap" }}>
          <Link href="/waitlist"><Button>Get early access</Button></Link>
          <Link href="/embedded"><Button variant="secondary">Open embedded app</Button></Link>
        </div>

        <div style={{ marginTop: 22, color:"rgba(255,255,255,0.6)", fontSize: 13 }}>
          Install happens from the backend URL: <code>/shopify/install?shop=yourstore.myshopify.com</code>
        </div>
      </main>
    </Container>
  );
}
