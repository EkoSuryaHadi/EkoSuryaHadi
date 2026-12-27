import os
import html

OUTPUT_PATH = "assets/impact.svg"

LEFT = [
    ("Upstream O&G", "KINANTI · Production", 48, 86, "#0284c7"),
    ("EPC Controls", "BoQ · Claim · EVM", 150, 56, "#334155"),
    ("Industrial IoT", "Modbus · MQTT · SCADA", 220, 48, "#0d9488"),
    ("Micro-SaaS", "Sebaraja · KurvaUp", 282, 42, "#64748b"),
]
MID = [
    ("Deterministic Python/SQL", "DuckDB · Parquet · Arps", 72, 68, "#0284c7"),
    ("Agentic AI & GraphRAG", "Multi-Agent · HITL Gate", 162, 68, "#0f172a"),
    ("Power BI & Web UI", "DAX · Next.js · Three.js", 252, 68, "#334155"),
]
RIGHT = [
    ("Production Forecast", "4-Layer ML + Monte Carlo", 54, 70, "#0284c7"),
    ("Audit-Ready Claims", "VO / EOT Evidence Trace", 142, 60, "#334155"),
    ("Live NOC & HMI", "Real-Time Anomaly Alert", 218, 52, "#0d9488"),
    ("B2B SaaS Delivery", "Contractor & Rental Ops", 284, 42, "#64748b"),
]
FLOWS_L_M = [
    (0, 0, "#0284c7", 0.28), (0, 1, "#0284c7", 0.20),
    (1, 0, "#334155", 0.16), (1, 1, "#334155", 0.20),
    (2, 0, "#0d9488", 0.18), (2, 2, "#0d9488", 0.16),
    (3, 2, "#64748b", 0.22),
]
FLOWS_M_R = [
    (0, 0, "#0284c7", 0.28), (0, 1, "#334155", 0.16),
    (1, 0, "#0284c7", 0.16), (1, 1, "#0f172a", 0.22),
    (1, 2, "#0d9488", 0.14), (2, 2, "#0d9488", 0.20),
    (2, 3, "#64748b", 0.24),
]

def esc(s: str) -> str:
    return html.escape(s, quote=False)

def bezier(x1, y1, x2, y2, color, opacity, stroke_w=22):
    cx = (x1 + x2) / 2
    return (
        f'<path d="M {x1} {y1} C {cx} {y1}, {cx} {y2}, {x2} {y2}" '
        f'fill="none" stroke="{color}" stroke-width="{stroke_w}" stroke-opacity="{opacity}" />'
    )

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    parts = []
    for li, mi, col, op in FLOWS_L_M:
        parts.append(bezier(225, LEFT[li][2] + LEFT[li][3]/2, 415, MID[mi][2] + MID[mi][3]/2, col, op))
    for mi, ri, col, op in FLOWS_M_R:
        parts.append(bezier(585, MID[mi][2] + MID[mi][3]/2, 775, RIGHT[ri][2] + RIGHT[ri][3]/2, col, op))
    for title, sub, y, h, col in LEFT:
        parts.append(
            f'<rect x="217" y="{y}" width="8" height="{h}" rx="2" fill="{col}" />'
            f'<text x="206" y="{y + h/2 - 2}" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a">{esc(title)}</text>'
            f'<text x="206" y="{y + h/2 + 12}" text-anchor="end" font-size="9" fill="#64748b">{esc(sub)}</text>'
        )
    for title, sub, y, h, col in MID:
        parts.append(
            f'<rect x="415" y="{y}" width="170" height="{h}" rx="6" fill="#ffffff" stroke="{col}" stroke-width="1.5" />'
            f'<text x="500" y="{y + h/2 - 2}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">{esc(title)}</text>'
            f'<text x="500" y="{y + h/2 + 13}" text-anchor="middle" font-size="9" fill="#64748b">{esc(sub)}</text>'
        )
    for title, sub, y, h, col in RIGHT:
        parts.append(
            f'<rect x="775" y="{y}" width="8" height="{h}" rx="2" fill="{col}" />'
            f'<text x="794" y="{y + h/2 - 2}" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">{esc(title)}</text>'
            f'<text x="794" y="{y + h/2 + 12}" text-anchor="start" font-size="9" fill="#64748b">{esc(sub)}</text>'
        )
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 355" width="100%" height="355">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="355" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="354" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">IMPACT LEDGER</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">DOMAIN -> ENGINE -> OUTCOME</text>
  <line x1="32" y1="48" x2="968" y2="48" stroke="#e2e8f0" stroke-width="1" />
  {"".join(parts)}
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()
