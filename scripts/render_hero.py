import html
import json
import os

STATS_PATH = "assets/github_stats.json"
OUTPUT_PATH = "assets/hero.svg"

NAME = "Eko Suryahadi"
TAGLINE = "Deterministic-hybrid AI, Industrial IoT & Upstream Analytics"
SUBLINE = "Senior Power BI Developer · EPC Project Controls · Balikpapan, Indonesia"

NODES = [
    {"label": "O&G", "color": "#0284c7"},
    {"label": "EPC", "color": "#334155"},
    {"label": "BI", "color": "#334155"},
    {"label": "IIoT", "color": "#0284c7"},
    {"label": "ML", "color": "#0284c7"},
    {"label": "AI", "color": "#0ea5e9"},
    {"label": "SaaS", "color": "#334155"},
]

ARCS = [
    (0, 2, "#94a3b8", True), (0, 4, "#0284c7", True),
    (1, 2, "#64748b", True), (1, 5, "#0ea5e9", True),
    (2, 4, "#94a3b8", True), (3, 4, "#0284c7", True),
    (3, 5, "#334155", True), (4, 5, "#0284c7", True),
    (5, 6, "#0ea5e9", True), (0, 3, "#cbd5e1", False),
    (1, 6, "#94a3b8", False), (2, 6, "#64748b", False),
    (3, 6, "#0284c7", False), (4, 6, "#cbd5e1", False),
]

def esc(s: str) -> str:
    return html.escape(str(s), quote=False)

def load_metrics():
    defaults = [
        ("15+ yrs", "OIL & GAS / EPC"),
        ("20+", "PUBLIC REPOS"),
        ("0", "TOTAL STARS"),
        ("0", "FOLLOWERS"),
    ]
    if not os.path.exists(STATS_PATH):
        return defaults
    with open(STATS_PATH, encoding="utf-8") as f:
        data = json.load(f)
    return [
        ("15+ yrs", "OIL & GAS / EPC"),
        (f"{data.get('public_repos', 0)}", "PUBLIC REPOS"),
        (f"{data.get('total_stars', 0)}", "TOTAL STARS"),
        (f"{data.get('followers', 0)}", "FOLLOWERS"),
    ]

def build_arc_svg(cx_start=650, y_base=115, spacing=52):
    elements = []
    for i, j, color, is_top in ARCS:
        x1 = cx_start + i * spacing
        x2 = cx_start + j * spacing
        rx = (x2 - x1) / 2
        ry = rx * (0.92 if is_top else 0.72)
        sweep = 1 if is_top else 0
        elements.append(
            f'<path d="M {x1} {y_base} A {rx:.1f} {ry:.1f} 0 0 {sweep} {x2} {y_base}" '
            f'fill="none" stroke="{color}" stroke-width="1.6" stroke-opacity="0.78" />'
        )
    for idx, node in enumerate(NODES):
        x = cx_start + idx * spacing
        elements.append(
            f'<circle cx="{x}" cy="{y_base}" r="16" fill="#ffffff" '
            f'stroke="{node["color"]}" stroke-width="1.8" />'
            f'<text x="{x}" y="{y_base + 4}" text-anchor="middle" '
            f'font-size="9.5" font-weight="700" fill="{node["color"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">'
            f'{esc(node["label"])}</text>'
        )
    return "\n  ".join(elements)

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    metrics = load_metrics()
    arcs_svg = build_arc_svg()
    metric_blocks = [
        f'<text x="{40 + idx * 145}" y="205" font-size="22" font-weight="800" fill="#0f172a">{esc(val)}</text>'
        f'<text x="{40 + idx * 145}" y="222" font-size="9" font-weight="600" letter-spacing="0.8" fill="#64748b">{esc(label)}</text>'
        for idx, (val, label) in enumerate(metrics)
    ]
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 260" width="100%" height="260">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="260" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="259" fill="none" stroke="#e2e8f0" rx="8" />
  <circle cx="44" cy="30" r="3.5" fill="#0284c7" />
  <text x="54" y="33" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="#64748b">
    {esc("GITHUB.COM/EKOSURYAHADI · SYSTEMS & ANALYTICS DOSSIER")}
  </text>
  <text x="40" y="80" font-size="38" font-weight="800" letter-spacing="-0.8" fill="#0f172a">{esc(NAME)}</text>
  <text x="40" y="106" font-size="14" font-weight="500" fill="#334155">{esc(TAGLINE)}</text>
  <text x="40" y="126" font-size="11.5" font-weight="400" fill="#64748b">{esc(SUBLINE)}</text>
  <rect x="40" y="142" width="150" height="26" rx="4" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.2" />
  <text x="115" y="159" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0369a1">ai.kurvaup.com</text>
  <rect x="200" y="142" width="142" height="26" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2" />
  <text x="271" y="159" text-anchor="middle" font-size="10.5" font-weight="600" fill="#334155">sebaraja.my.id</text>
  <line x1="40" y1="180" x2="590" y2="180" stroke="#e2e8f0" stroke-width="1" />
  {"".join(metric_blocks)}
  {arcs_svg}
  <text x="806" y="232" text-anchor="middle" font-size="9" font-weight="600" letter-spacing="1" fill="#94a3b8">
    CROSS-DOMAIN ARCHITECTURE
  </text>
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()
