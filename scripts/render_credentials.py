import html
import json
import math
import os

STATS_PATH = "assets/github_stats.json"
OUTPUT_PATH = "assets/credentials.svg"

CREDENTIALS = [
    ("Senior Power BI & DAX Architecture", "KINANTI Production · Investment Feasibility 2026"),
    ("EPC Project Controls & EVM", "BoQ Opname · VO / EOT Claim · ASME B31G / API 1160"),
    ("Deterministic-Hybrid ML & Agents", "XGBoost · LSTM · Arps DCA · GraphRAG · HITL"),
    ("Industrial IoT & Lakehouse", "DuckDB · Parquet · PostgreSQL · Modbus / MQTT"),
]

CERT_BADGES = [
    ("Podman Compose", "Containerized ML"),
    ("Next.js + Vercel", "Edge & Cloudflare"),
    ("FastAPI + Python", "Data & API Runtime"),
    ("Multi-Agent Ops", "VPS & Telegram Gate"),
]

def esc(s: str) -> str:
    return html.escape(str(s), quote=False)

def load_rings():
    defaults = [
        ("Python", 0.92, "#0284c7"),
        ("SQL / DuckDB", 0.84, "#0d9488"),
        ("TypeScript", 0.72, "#0f172a"),
        ("DAX / BI", 0.66, "#64748b"),
    ]
    if not os.path.exists(STATS_PATH):
        return defaults
    with open(STATS_PATH, encoding="utf-8") as f:
        langs = json.load(f).get("top_languages", [])
    if not langs:
        return defaults
    max_c = max(x.get("count", 1) for x in langs[:4]) or 1
    palette = ["#0284c7", "#0d9488", "#0f172a", "#64748b"]
    rings = []
    for i, item in enumerate(langs[:4]):
        ratio = max(0.28, min(0.96, item.get("count", 1) / max_c))
        rings.append((item.get("name", "Code"), ratio, palette[i]))
    return rings

def arc_path(cx, cy, r, frac):
    start_deg = -90
    end_deg = -90 + 360 * frac
    a1 = math.radians(start_deg)
    a2 = math.radians(end_deg)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
    large = 1 if (end_deg - start_deg) > 180 else 0
    return f"M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}"

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    rings = load_rings()
    cx, cy = 160, 156
    ring_svg = []

    for i, (label, frac, col) in enumerate(rings):
        r = 74 - i * 14
        lx = 46 + (i % 2) * 124
        ly = 272 + (i // 2) * 20
        ring_svg.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e2e8f0" stroke-width="8" />'
            f'<path d="{arc_path(cx, cy, r, frac)}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" />'
            f'<circle cx="{lx}" cy="{ly - 3}" r="3.5" fill="{col}" />'
            f'<text x="{lx + 9}" y="{ly}" font-size="9.5" font-weight="600" fill="{col}">{esc(label)}</text>'
        )

    cred_svg = []
    for i, (title, sub) in enumerate(CREDENTIALS):
        y = 104 + i * 52
        cred_svg.append(
            f'<circle cx="322" cy="{y - 4}" r="4" fill="#0284c7" />'
            f'<text x="336" y="{y}" font-size="12" font-weight="700" fill="#0f172a">{esc(title)}</text>'
            f'<text x="336" y="{y + 16}" font-size="10" fill="#64748b">{esc(sub)}</text>'
        )

    badge_svg = []
    for i, (title, sub) in enumerate(CERT_BADGES):
        y = 84 + i * 58
        badge_svg.append(
            f'<rect x="710" y="{y}" width="256" height="46" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" />'
            f'<text x="724" y="{y + 20}" font-size="11.5" font-weight="700" fill="#0f172a">{esc(title)}</text>'
            f'<text x="724" y="{y + 35}" font-size="9.5" fill="#64748b">{esc(sub)}</text>'
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 325" width="100%" height="325">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="325" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="324" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">{esc("SCALE & CREDENTIALS")}</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">{esc("LANGUAGE DISTRIBUTION & CAPABILITIES")}</text>
  <line x1="32" y1="48" x2="968" y2="48" stroke="#e2e8f0" stroke-width="1" />
  {"".join(ring_svg)}
  {"".join(cred_svg)}
  {"".join(badge_svg)}
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()

