import html
import json
import os

STATS_PATH = "assets/github_stats.json"
OUTPUT_PATH = "assets/chronicle.svg"

TRACKS = [
    ("KINANTI ML", "#0284c7", 118, 224),
    ("Gaung & IIoT", "#0d9488", 132, 238),
    ("EPC & Claim AI", "#0f172a", 146, 252),
    ("Sebaraja SaaS", "#334155", 160, 266),
    ("KurvaUp BoQFlow", "#0284c7", 174, 280),
    ("Power BI & DAX", "#64748b", 188, 294),
    ("3D Twin & HMI", "#475569", 202, 308),
]

BARS = [38, 52, 44, 66, 58, 74, 68, 82, 76, 90, 86, 96]

def esc(s: str) -> str:
    return html.escape(str(s), quote=False)

def load_right_list():
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH, encoding="utf-8") as f:
            repos = json.load(f).get("top_repos", [])
        if repos:
            return [(r["name"], f"{r['language']} · {r['stars']}★") for r in repos[:7]]
    return [
        ("kinanti-forecast", "Python · ML"),
        ("gaung-etl-platform", "DuckDB · FastAPI"),
        ("epc-claim-vo", "GraphRAG · SQL"),
        ("sebaraja-web", "Next.js · SaaS"),
        ("kurvaup-boqflow", "B2B · Billing"),
        ("hinet-live-panel", "MQTT · HMI"),
        ("rdmp-digital-twin", "Three.js · RTS"),
    ]

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    parts = []

    for i, h in enumerate(BARS):
        x = 46 + i * 16
        y = 112 - h
        col = "#0284c7" if i >= 9 else ("#334155" if i >= 5 else "#94a3b8")
        parts.append(f'<rect x="{x}" y="{y}" width="11" height="{h}" rx="2" fill="{col}" />')

    for label, col, y1, y2 in TRACKS:
        d = (
            f"M 244 {y1} L 735 {y1} "
            f"C 782 {y1}, 782 {y2}, 735 {y2} "
            f"L 244 {y2} C 202 {y2}, 202 332, 244 332 L 735 332"
        )
        parts.append(
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4.2" stroke-opacity="0.72" />'
        )
        parts.append(
            f'<circle cx="244" cy="{y1}" r="3.5" fill="{col}" />'
        )

    for idx, (name, meta) in enumerate(load_right_list()):
        y = 128 + idx * 30
        col = TRACKS[idx % len(TRACKS)][1]
        parts.append(
            f'<circle cx="806" cy="{y - 4}" r="4.5" fill="{col}" />'
            f'<text x="818" y="{y}" font-size="10.5" font-weight="700" fill="#0f172a">{esc(name)}</text>'
            f'<text x="968" y="{y}" text-anchor="end" font-size="9" fill="#64748b">{esc(meta)}</text>'
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 375" width="100%" height="375">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="375" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="374" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">REPOSITORY CHRONICLE</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">CONTINUOUS DELIVERY TRACKS</text>
  <text x="32" y="54" font-size="10.5" fill="#64748b">{esc("Multi-lane evolution from upstream forecasting & IIoT telemetry to B2B SaaS products")}</text>
  <line x1="32" y1="66" x2="968" y2="66" stroke="#e2e8f0" stroke-width="1" />
  {"".join(parts)}
  <text x="485" y="356" text-anchor="middle" font-size="9" font-weight="600" letter-spacing="1" fill="#94a3b8">
    2024 - 2026 · DETERMINISTIC PIPELINES · AUTOMATED RELEASES
  </text>
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()
