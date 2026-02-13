import React from "react";
export const metadata = { title: "Payout Health", description: "Payout clarity + rare, high-signal alerts for Shopify." };
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body style={{margin:0,fontFamily:"ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial",background:"#0b0b0b",color:"white"}}>{children}</body></html>;
}
