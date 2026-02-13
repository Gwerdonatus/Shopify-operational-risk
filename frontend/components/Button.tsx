import React from "react";
type Props = React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "primary" | "secondary" };
export function Button({ variant="primary", style, ...props }: Props) {
  const base: React.CSSProperties = { borderRadius: 12, padding: "10px 14px", fontWeight: 600, border: "1px solid rgba(255,255,255,0.15)", cursor: "pointer" };
  const variants: Record<string, React.CSSProperties> = { primary: { background: "white", color: "#0b0b0b" }, secondary: { background: "transparent", color: "white" } };
  return <button {...props} style={{ ...base, ...variants[variant], ...style }} />;
}
