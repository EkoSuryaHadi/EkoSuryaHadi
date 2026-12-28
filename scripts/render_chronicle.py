import html
import json
import os

STATS_PATH = "assets/github_stats.json"
OUTPUT_PATH = "assets/chronicle.svg"

LANES = [
    {
        "name": "Upstream O&G",
        "sub": "Forecasting & ML",
        "color": "#0284c7",
        "tint": "#f0f9ff",
        "milestones": [
            (238, "Arps DCA & BI", "Production DB", False),
            (422, "KINANTI 4-Layer", "XGBoost · LSTM", False),
            (614, "Multi-Agent HITL", "Live Ops 2026", True),
        ],
    },
    {
        "name": "Industrial IoT",
        "sub": "Telemetry & ETL",
        "color": "#0d9488",
        "tint": "#f0fdfa",
        "milestones": [
            (256, "Modbus / MQTT", "Edge Sensors", False),
            (442, "Gaung Lakehouse", "DuckDB · Parquet", False),
            (622, "HINET & 3D Twin", "Web HMI · Three.js", True),
        ],
    },
    {
        "name": "EPC Controls",
        "sub": "EVM & Claims",
        "color": "#334155",
        "tint": "#f8fafc",
        "milestones": [
            (232, "EVM & Invest 26", "Power BI · DAX", False),
            (414, "Pipe RUL Engine", "ASME B31G", False),
            (606, "GraphRAG Claim", "VO / EOT Audit", True),
        ],
    },
    {
        "name": "Micro-SaaS",
        "sub": "B2B Products",
        "color": "#0f172a",
        "tint": "#f8fafc",
        "milestones": [
            (278, "Sebaraja Rental", "Next.js · Edge", False),
            (464, "KurvaUp BoQFlow", "Contractor Ops", False),
            (626, "BatuNet ERP AI", "9-Agent Suite", True),
        ],
    },
]

LANG_COLORS = {
    "Python": "#0284c7",
    "TypeScript": "#0d9488",
    "JavaScript": "#334155",
    "HTML": "#64748b",
}


def esc(s: str) -> str:
    return html.escape(str(s), quote=False)


def load_stats():
    total_repos = "20+"
    items = []
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH, encoding="utf-8") as f:
            data = json.load(f)
        total_repos = str(data.get("public_repos", "20+"))
        username = str(data.get("username", "")).lower()
        repos = [
            r for r in data.get("top_repos", [])
            if str(r.get("name", "")).lower() != username
        ]
        for r in repos[:6]:
            name = str(r.get("name", "repo"))
            if len(name) > 19:
                name = name[:18] + "…"
            lang = r.get("language") or "Code"
            stars = r.get("stars", 0)
            meta = f"{lang} · {stars}★" if stars else lang
            items.append((name, lang, meta))
    if not items:
        items = [
            ("kinanti-forecast", "Python", "Python"),
            ("gaung-etl-platform", "Python", "DuckDB · API"),
            ("epc-claim-vo", "Python", "GraphRAG"),
            ("sebaraja-web", "TypeScript", "Next.js"),
            ("kurvaup-boqflow", "TypeScript", "TypeScript"),
            ("hinet-live-panel", "JavaScript", "MQTT · HMI"),
        ]
    return total_repos, items


def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    total_repos, active_repos = load_stats()
    parts = []

    # Column header labels for the roadmap
    parts.append(
        '<text x="32" y="90" font-size="8.5" font-weight="700" letter-spacing="0.8" fill="#64748b">DOMAIN TRACK</text>'
    )

    # Year header labels & LIVE badge
    year_guides = [
        (190, "2024"),
        (376, "2025"),
        (562, "2026"),
    ]
    for gx, label in year_guides:
        parts.append(
            f'<text x="{gx}" y="90" text-anchor="middle" font-size="9" font-weight="700" '
            f'letter-spacing="0.6" fill="#334155">{esc(label)}</text>'
        )
    parts.append(
        '<rect x="676" y="79" width="34" height="14" rx="3" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1" />'
        '<text x="693" y="89" text-anchor="middle" font-size="7.5" font-weight="800" letter-spacing="0.6" fill="#0284c7">LIVE</text>'
    )

    # Layer 1: Swimlane background bands + left accent bars + lane labels
    lane_start_y = 104
    lane_h = 56
    lane_gap = 8
    for idx, lane in enumerate(LANES):
        top_y = lane_start_y + idx * (lane_h + lane_gap)
        cy = top_y + lane_h // 2
        col = lane["color"]
        tint = lane["tint"]

        parts.append(
            f'<rect x="32" y="{top_y}" width="676" height="{lane_h}" rx="5" fill="{tint}" stroke="#e2e8f0" stroke-width="0.8" />'
            f'<rect x="32" y="{top_y}" width="3.5" height="{lane_h}" rx="1.5" fill="{col}" />'
            f'<text x="45" y="{cy - 3}" font-size="10.5" font-weight="700" fill="#0f172a">{esc(lane["name"])}</text>'
            f'<text x="45" y="{cy + 11}" font-size="8.5" fill="#64748b">{esc(lane["sub"])}</text>'
        )

    # Layer 2: Continuous vertical year & LIVE dashed guide lines across swimlanes
    for gx, _ in year_guides:
        parts.append(
            f'<line x1="{gx}" y1="98" x2="{gx}" y2="352" stroke="#cbd5e1" stroke-width="1" stroke-opacity="0.65" stroke-dasharray="3,3" />'
        )
    parts.append(
        '<line x1="693" y1="98" x2="693" y2="352" stroke="#7dd3fc" stroke-width="1.2" stroke-opacity="0.75" stroke-dasharray="3,3" />'
    )

    # Layer 3: Timeline rails, milestone nodes & labels
    for idx, lane in enumerate(LANES):
        top_y = lane_start_y + idx * (lane_h + lane_gap)
        cy = top_y + lane_h // 2
        col = lane["color"]

        ms = lane["milestones"]
        first_x = ms[0][0]
        last_x = ms[-1][0]
        parts.append(
            f'<line x1="176" y1="{cy}" x2="693" y2="{cy}" stroke="#cbd5e1" stroke-width="1.5" />'
            f'<line x1="{first_x}" y1="{cy}" x2="{last_x}" y2="{cy}" stroke="{col}" stroke-width="2.5" stroke-opacity="0.85" />'
            f'<line x1="{last_x}" y1="{cy}" x2="693" y2="{cy}" stroke="{col}" stroke-width="2" stroke-dasharray="3,3" stroke-opacity="0.55" />'
        )

        for mx, title, sub, is_active in ms:
            if is_active:
                parts.append(
                    f'<circle cx="{mx}" cy="{cy}" r="8.5" fill="{col}" fill-opacity="0.14" />'
                    f'<circle cx="{mx}" cy="{cy}" r="4.8" fill="{col}" stroke="#ffffff" stroke-width="1.5" />'
                )
            else:
                parts.append(
                    f'<circle cx="{mx}" cy="{cy}" r="4.5" fill="#ffffff" stroke="{col}" stroke-width="2" />'
                )
            parts.append(
                f'<text x="{mx}" y="{cy - 12}" text-anchor="middle" font-size="9.2" font-weight="700" fill="#0f172a">{esc(title)}</text>'
                f'<text x="{mx}" y="{cy + 19}" text-anchor="middle" font-size="8" fill="#64748b">{esc(sub)}</text>'
            )

    # Vertical divider before Active Repositories panel
    parts.append('<line x1="726" y1="80" x2="726" y2="352" stroke="#e2e8f0" stroke-width="1" />')

    # Right column header + live repo count pill
    parts.append(
        '<text x="742" y="90" font-size="8.5" font-weight="700" letter-spacing="0.8" fill="#64748b">ACTIVE REPOSITORIES</text>'
        '<rect x="908" y="78" width="60" height="16" rx="3" fill="#f0f9ff" stroke="#bae6fd" stroke-width="0.9" />'
        f'<text x="938" y="89" text-anchor="middle" font-size="8" font-weight="700" fill="#0369a1">{esc(total_repos)} REPOS</text>'
    )

    # Active repositories list (6 compact cards aligned flush to y=104..352)
    for idx, (name, lang, meta) in enumerate(active_repos):
        ry = 104 + idx * 42.4
        dot_col = LANG_COLORS.get(lang, "#64748b")
        parts.append(
            f'<rect x="742" y="{ry:.1f}" width="226" height="36" rx="5" fill="#f8fafc" stroke="#e2e8f0" stroke-width="0.9" />'
            f'<circle cx="755" cy="{ry + 18:.1f}" r="3.5" fill="{dot_col}" />'
            f'<text x="766" y="{ry + 21.5:.1f}" font-size="9.8" font-weight="700" fill="#0f172a">{esc(name)}</text>'
            f'<text x="958" y="{ry + 21.5:.1f}" text-anchor="end" font-size="8.2" font-weight="600" fill="#64748b">{esc(meta)}</text>'
        )

    # Footer legend + tagline
    parts.append(
        '<circle cx="38" cy="376" r="3.5" fill="#ffffff" stroke="#0284c7" stroke-width="1.8" />'
        '<text x="48" y="379" font-size="8.5" font-weight="600" fill="#64748b">Shipped Milestone</text>'
        '<circle cx="152" cy="376" r="6" fill="#0284c7" fill-opacity="0.16" />'
        '<circle cx="152" cy="376" r="3.5" fill="#0284c7" />'
        '<text x="163" y="379" font-size="8.5" font-weight="600" fill="#64748b">Active 2026 Track</text>'
        '<text x="968" y="379" text-anchor="end" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="#94a3b8">'
        '2024 – 2026 · DETERMINISTIC PIPELINES · CONTINUOUS SHIPPING</text>'
    )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 395" width="100%" height="395">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="395" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="394" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">REPOSITORY CHRONICLE</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">ENGINEERING ROADMAP · 2024 – 2026</text>
  <text x="32" y="54" font-size="10.5" fill="#64748b">{esc("Domain swimlanes tracking production milestones from BI & EPC controls to Deterministic-Hybrid AI")}</text>
  <line x1="32" y1="68" x2="968" y2="68" stroke="#e2e8f0" stroke-width="1" />
  {"".join(parts)}
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    render()
