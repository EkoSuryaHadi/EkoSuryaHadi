import os
import html

OUTPUT_PATH = "assets/periodic-table.svg"

ELEMENTS = [
    (0, 0, "Ki", "01", "KINANTI ML", "4-Layer Forecast", "ai"),
    (1, 0, "Ma", "02", "Multi-Agent", "Well Intervent.", "ai"),
    (2, 0, "Eg", "03", "ESG Agent", "Claude + PG", "ai"),
    (6, 0, "Ep", "04", "EPC Claim", "GraphRAG VO", "ai"),
    (7, 0, "Rk", "05", "RKBI Track", "Procurement", "epc"),
    (0, 1, "Ga", "06", "Gaung ETL", "DuckDB/Parquet", "iiot"),
    (1, 1, "Ii", "07", "IIoT Site", "Modbus / MQTT", "iiot"),
    (2, 1, "Hi", "08", "HINET Panel", "Web HMI Glass", "iiot"),
    (5, 1, "Rd", "09", "3D Twin", "RDMP Three.js", "iiot"),
    (6, 1, "Hm", "10", "Hermes", "Auto MultiAgent", "ai"),
    (7, 1, "Bn", "11", "BatuNet", "9-Agent ERP", "ai"),
    (0, 2, "Sb", "12", "Sebaraja", "Rental SaaS", "saas"),
    (1, 2, "Ku", "13", "KurvaUp", "BoQFlow B2B", "saas"),
    (2, 2, "Kt", "14", "Kulakan", "Token App", "saas"),
    (3, 2, "Va", "15", "Valoris", "EVM Control", "epc"),
    (4, 2, "Pl", "16", "Pipe RUL", "ASME B31G", "epc"),
    (5, 2, "Sc", "17", "EPC Supply", "Delay Predict", "epc"),
    (6, 2, "Sf", "18", "SafetyPro", "HSE Risk AI", "epc"),
    (7, 2, "Bi", "19", "Invest 26", "Power BI NPV", "epc"),
]

CAT_STYLE = {
    "ai":   ("#f0f9ff", "#0284c7", "#0369a1"),
    "iiot": ("#f8fafc", "#334155", "#0f172a"),
    "saas": ("#f0fdfa", "#0d9488", "#0f766e"),
    "epc":  ("#ffffff", "#94a3b8", "#334155"),
}

def esc(s: str) -> str:
    return html.escape(s, quote=False)

def render():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    cell_w, cell_h, gap = 110, 82, 8
    start_x, start_y = 32, 74
    cells = []
    for col, row, sym, num, title, sub, cat in ELEMENTS:
        x = start_x + col * (cell_w + gap)
        y = start_y + row * (cell_h + gap)
        bg, stroke, sym_color = CAT_STYLE[cat]
        cells.append(f'''
  <g transform="translate({x}, {y})">
    <rect width="{cell_w}" height="{cell_h}" rx="5" fill="{bg}" stroke="{stroke}" stroke-width="1.3" />
    <text x="8" y="15" font-size="8.5" font-weight="600" fill="#64748b">{esc(num)}</text>
    <text x="8" y="46" font-size="24" font-weight="800" fill="{sym_color}" letter-spacing="-0.5">{esc(sym)}</text>
    <text x="8" y="62" font-size="9.5" font-weight="700" fill="#0f172a">{esc(title)}</text>
    <text x="8" y="74" font-size="8" font-weight="500" fill="#64748b">{esc(sub)}</text>
  </g>''')
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 365" width="100%" height="365">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="1000" height="365" fill="#ffffff" rx="8" />
  <rect x="0.5" y="0.5" width="999" height="364" fill="none" stroke="#e2e8f0" rx="8" />
  <text x="32" y="34" font-size="18" font-weight="800" letter-spacing="0.6" fill="#0f172a">PERIODIC TABLE OF REPOSITORIES</text>
  <text x="32" y="52" font-size="10.5" font-weight="500" fill="#64748b">{esc("Curated production systems across Oil & Gas ML, IIoT Lakehouse, EPC Controls & Micro-SaaS")}</text>
  <g transform="translate(640, 26)">
    <rect x="0" y="0" width="10" height="10" rx="2" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.2" />
    <text x="15" y="9" font-size="9.5" font-weight="600" fill="#334155">AI / Agents</text>
    <rect x="85" y="0" width="10" height="10" rx="2" fill="#f8fafc" stroke="#334155" stroke-width="1.2" />
    <text x="100" y="9" font-size="9.5" font-weight="600" fill="#334155">IIoT / ETL</text>
    <rect x="165" y="0" width="10" height="10" rx="2" fill="#f0fdfa" stroke="#0d9488" stroke-width="1.2" />
    <text x="180" y="9" font-size="9.5" font-weight="600" fill="#334155">Micro-SaaS</text>
    <rect x="255" y="0" width="10" height="10" rx="2" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" />
    <text x="270" y="9" font-size="9.5" font-weight="600" fill="#334155">EPC / BI</text>
  </g>
  <line x1="32" y1="62" x2="968" y2="62" stroke="#e2e8f0" stroke-width="1" />
  {"".join(cells)}
</svg>'''
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH}")

if __name__ == "__main__":
    render()
