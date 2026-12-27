import os
import html

OUTPUT_PATH = "assets/architecture.svg"

STEPS = [
    ("01", "Ingest", "Modbus / SQL / Docs", "#64748b"),
    ("02", "Deterministic", "DuckDB · Python Calc", "#0284c7"),
    ("03", "ML / GraphRAG", "XGBoost · NetworkX", "#0284c7"),
    ("04", "Reason", "LLM Narrative Synth", "#334155"),
    ("05", "HITL Gate", "Human Approval", "#0d9488"),
    ("06", "Deploy", "Power BI · Next.js", "#0f172a"),
]

def esc(s: str) -> str:
    return html.escape(s, quote=False)

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    nodes = []
    start_x, spacing, y = 95, 162, 115
    nodes.append(
        f'<line x1="{start_x}" y1="{y}" x2="{start_x + spacing * (len(STEPS)-1)}" y2="{y}" '
        f'stroke="#cbd5e1" stroke-width="2" />'
    )
    for i, (num, title, sub, col) in enumerate(STEPS):
        x = start_x + i * spacing
        bg = "#f0f9ff" if col == "#0284c7" else "#ffffff"
        nodes.append(f'''
  <g transform="translate({x}, {y})">
    <circle r="26" fill="{bg}" stroke="{col}" stroke-width="2" />
    <text y="5" text-anchor="middle" font-size="11" font-weight="800" fill="{col}">{esc(num)}</text>
    <text y="46" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">{esc(title)}</text>
    <text y="62" text-anchor="middle" font-size="9" fill="#64748b">{esc(sub)}</text>
  </g>''')
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 220" width="100%" height="220">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="220" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="219" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">{esc("PRODUCTION AGENTIC AI & DETERMINISTIC PIPELINE")}</text>
  <text x="968" y="32" text-anchor="end" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="#64748b">ZERO-HALLUCINATION CALCULATION BOUNDARY</text>
  <line x1="32" y1="48" x2="968" y2="48" stroke="#e2e8f0" stroke-width="1" />
  {"".join(nodes)}
  <path d="M 905 186 L 905 198 L 95 198 L 95 186" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4,4" />
  <text x="500" y="210" text-anchor="middle" font-size="8.5" font-weight="600" letter-spacing="1" fill="#94a3b8">
    CONTINUOUS TELEMETRY · AUDIT LOGGING · MODEL RETRAINING
  </text>
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()
