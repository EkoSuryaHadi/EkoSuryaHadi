import html
import json
import os

STATS_PATH = "assets/github_stats.json"
OUTPUT_PATH = "assets/chronicle.svg"

TRACKS = [
    ("KINANTI ML", "#0284c7", 156, 250),
    ("Gaung & IIoT", "#0d9488", 169, 263),
    ("EPC & Claim AI", "#0f172a", 182, 276),
    ("Sebaraja SaaS", "#334155", 195, 289),
    ("KurvaUp BoQFlow", "#0284c7", 208, 302),
    ("Power BI & DAX", "#64748b", 221, 315),
    ("3D Twin & HMI", "#475569", 234, 328),
]

BARS = [24, 34, 29, 43, 38, 49, 44, 54, 50, 59, 56, 63]

def esc(s: str) -> str:
    return html.escape(str(s), quote=False)

def load_right_list():
    items = []
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH, encoding="utf-8") as f:
            repos = json.load(f).get("top_repos", [])
        for r in repos[:7]:
            name = str(r.get("name", "repo"))
            if len(name) > 18:
                name = name[:17] + "…"
            items.append((name, f"{r.get('language') or 'Code'} · {r.get('stars', 0)}★"))
    if items:
        return items
    return [
        ("kinanti-forecast", "Python · ML"),
        ("gaung-etl-platform", "DuckDB · API"),
        ("epc-claim-vo", "GraphRAG"),
        ("sebaraja-web", "Next.js"),
        ("kurvaup-boqflow", "BoQFlow"),
        ("hinet-live-panel", "MQTT · HMI"),
        ("rdmp-digital-twin", "Three.js"),
    ]

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    parts = []

    # Bar chart diposisikan aman di bawah garis header (y=78..143)
    bar_base_y = 143
    for i, h in enumerate(BARS):
        x = 42 + i * 15
        y = bar_base_y - h
        col = "#0284c7" if i >= 9 else ("#334155" if i >= 5 else "#94a3b8")
        parts.append(f'<rect x="{x}" y="{y}" width="10" height="{h}" rx="2" fill="{col}" />')
    parts.append('<text x="42" y="157" font-size="8.5" font-weight="600" fill="#64748b">VELOCITY INDEX</text>')

    # Track garis melengkung dipindah ke area tengah (x=242..700)
    for _, col, y1, y2 in TRACKS:
        d = (
            f"M 242 {y1} L 690 {y1} "
            f"C 732 {y1}, 732 {y2}, 690 {y2} "
            f"L 242 {y2} C 204 {y2}, 204 352, 242 352 L 690 352"
        )
        parts.append(
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-opacity="0.72" />'
        )
        parts.append(f'<circle cx="242" cy="{y1}" r="3.5" fill="{col}" />')

    # Kolom kanan diberi ruang lebih lebar (x=760..968) & pemisah vertikal
    parts.append('<line x1="748" y1="82" x2="748" y2="356" stroke="#e2e8f0" stroke-width="1" />')
    parts.append('<text x="762" y="98" font-size="9" font-weight="700" letter-spacing="0.8" fill="#64748b">ACTIVE REPOSITORIES</text>')
    for idx, (name, meta) in enumerate(load_right_list()):
        y = 126 + idx * 34
        col = TRACKS[idx % len(TRACKS)][1]
        parts.append(
            f'<circle cx="766" cy="{y - 4}" r="4" fill="{col}" />'
            f'<text x="777" y="{y}" font-size="10" font-weight="700" fill="#0f172a">{esc(name)}</text>'
            f'<text x="968" y="{y}" text-anchor="end" font-size="8.5" fill="#64748b">{esc(meta)}</text>'
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 390" width="100%" height="390">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="390" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="389" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">REPOSITORY CHRONICLE</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">CONTINUOUS DELIVERY TRACKS</text>
  <text x="32" y="54" font-size="10.5" fill="#64748b">{esc("Multi-lane evolution from upstream forecasting & IIoT telemetry to B2B SaaS products")}</text>
  <line x1="32" y1="68" x2="968" y2="68" stroke="#e2e8f0" stroke-width="1" />
  {"".join(parts)}
  <text x="470" y="375" text-anchor="middle" font-size="8.5" font-weight="600" letter-spacing="1" fill="#94a3b8">
    2024 - 2026 · DETERMINISTIC PIPELINES · AUTOMATED RELEASES
  </text>
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()

