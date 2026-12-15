"""Generate the profile README images in the Blog's style, in a dark and a light variant.

Run from the repo root:  python scripts/build_svg.py
Writes assets/<name>-dark.svg and assets/<name>-light.svg.
Colors and fonts follow https://nguyenndinhquy.github.io/Blog (zinc palette, 4px radius,
IBM Plex Sans + JetBrains Mono, blue accent). Images loaded through <img> cannot fetch web
fonts, so each stack falls back to common system fonts with similar metrics.
"""
from pathlib import Path

THEMES = {
    "dark": dict(bg="#09090B", surface="#18181B", border="#27272A", text="#FAFAFA",
                 body="#D4D4D8", muted="#A1A1AA", faint="#71717A", accent="#60A5FA", ok="#4ADE80"),
    "light": dict(bg="#FAFAFA", surface="#FFFFFF", border="#E4E4E7", text="#09090B",
                  body="#3F3F46", muted="#475569", faint="#71717A", accent="#2563EB", ok="#16A34A"),
}

SANS = "'IBM Plex Sans', 'Segoe UI', system-ui, -apple-system, Roboto, Ubuntu, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, 'SF Mono', Menlo, 'DejaVu Sans Mono', monospace"


def style(extra=""):
    return f"""<style>
    .s {{ font-family: {SANS}; }}
    .m {{ font-family: {MONO}; }}
    {extra}
  </style>"""


def check(x, y, color, size=14):
    """A drawn check mark, so it never depends on a font having the glyph."""
    s = size / 14
    return (f'<path d="M{x} {y} l{4*s:.1f} {4*s:.1f} l{8*s:.1f} {-9*s:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


def header(t):
    w, h = 1200, 380
    nodes = ["DEVICES", "ETL", "POSTGIS", "DASHBOARD"]
    nw, gap, ny = 150, 64, 290
    x0 = (w - (len(nodes) * nw + (len(nodes) - 1) * gap)) // 2
    parts = []
    for i, name in enumerate(nodes):
        x = x0 + i * (nw + gap)
        parts.append(f'<rect x="{x}" y="{ny}" width="{nw}" height="44" rx="4" fill="{t["surface"]}" '
                     f'stroke="{t["border"]}" class="n n{i}"/>')
        parts.append(f'<text x="{x + nw/2}" y="{ny + 27}" class="m" font-size="13" fill="{t["body"]}" '
                     f'text-anchor="middle" letter-spacing="1">{name}</text>')
        if i < len(nodes) - 1:
            a, b = x + nw, x + nw + gap
            parts.append(f'<path d="M{a} {ny+22} H{b}" stroke="{t["border"]}" stroke-width="2"/>')
            parts.append(f'<circle r="3.5" fill="{t["accent"]}"><animateMotion dur="1.6s" '
                         f'begin="-{i*0.4:.1f}s" repeatCount="indefinite" path="M{a} {ny+22} H{b}"/></circle>')
    pipe = "\n    ".join(parts)
    css = f""".n {{ animation: lit 3.2s ease-in-out infinite; }}
    .n1 {{ animation-delay: .8s; }} .n2 {{ animation-delay: 1.6s; }} .n3 {{ animation-delay: 2.4s; }}
    @keyframes lit {{ 0%,100% {{ stroke: {t["border"]}; }} 25% {{ stroke: {t["accent"]}; }} }}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Nguyen Dinh Quy, Data Engineer, open to internship and junior roles">
  {style(css)}
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="{t["bg"]}" stroke="{t["border"]}"/>
  <text x="600" y="72" class="m" font-size="15" font-weight="500" fill="{t["accent"]}" text-anchor="middle" letter-spacing="2.2">DATA ENGINEER · OPEN TO INTERNSHIP &amp; JUNIOR ROLES</text>
  <text x="600" y="134" class="s" font-size="52" font-weight="600" fill="{t["text"]}" text-anchor="middle" letter-spacing="-1">Nguyen Dinh Quy</text>
  <text x="600" y="182" class="s" font-size="21" fill="{t["body"]}" text-anchor="middle">I build data pipelines that take raw device signals, clean them, and land</text>
  <text x="600" y="212" class="s" font-size="21" fill="{t["body"]}" text-anchor="middle">them in PostgreSQL/PostGIS where people can query, monitor, and decide.</text>
  <text x="600" y="252" class="s" font-size="17" fill="{t["muted"]}" text-anchor="middle">Information Systems at HUTECH · Graduating January 2027 · Ho Chi Minh City</text>
  <g>
    {pipe}
  </g>
</svg>
"""


def project(t, eyebrow, title, desc, stats, role):
    w, h = 600, 300
    d = "".join(f'<text x="28" y="{124 + i*25}" class="s" font-size="17" fill="{t["muted"]}">{line}</text>'
                for i, line in enumerate(desc))
    st = []
    for i, (num, label) in enumerate(stats):
        x = 28 + i * 184
        st.append(f'<text x="{x}" y="204" class="s" font-size="28" font-weight="600" fill="{t["text"]}">{num}</text>')
        st.append(f'<text x="{x}" y="230" class="s" font-size="15" fill="{t["faint"]}">{label}</text>')
    stats_svg = "".join(st)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
  {style()}
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="{t["surface"]}" stroke="{t["border"]}"/>
  <text x="28" y="46" class="m" font-size="14" font-weight="500" fill="{t["accent"]}" letter-spacing="1.6">{eyebrow}</text>
  <text x="28" y="88" class="s" font-size="28" font-weight="600" fill="{t["text"]}" letter-spacing="-.4">{title}</text>
  {d}
  {stats_svg}
  <path d="M28 252 H572" stroke="{t["border"]}"/>
  <text x="28" y="280" class="m" font-size="14" fill="{t["faint"]}">Role: <tspan fill="{t["body"]}">{role}</tspan></text>
  <text x="572" y="280" class="s" font-size="15" font-weight="600" fill="{t["accent"]}" text-anchor="end">Read case study →</text>
</svg>
"""


def featured(t, eyebrow, title, desc, stats, role, nodes, cta):
    """A full-width project card: text and stats on the left, an animated pipeline on the right."""
    w, h = 1200, 300
    d = "".join(f'<text x="28" y="{124 + i*25}" class="s" font-size="17" fill="{t["muted"]}">{line}</text>'
                for i, line in enumerate(desc))
    st = []
    for i, (num, label) in enumerate(stats):
        x = 28 + i * 184
        st.append(f'<text x="{x}" y="204" class="s" font-size="28" font-weight="600" fill="{t["text"]}">{num}</text>')
        st.append(f'<text x="{x}" y="230" class="s" font-size="15" fill="{t["faint"]}">{label}</text>')
    nw, gap, ny = 120, 20, 150
    x0 = w - 28 - (len(nodes) * nw + (len(nodes) - 1) * gap)
    parts = []
    for i, name in enumerate(nodes):
        x = x0 + i * (nw + gap)
        parts.append(f'<rect x="{x}" y="{ny}" width="{nw}" height="44" rx="4" fill="{t["bg"]}" '
                     f'stroke="{t["border"]}" class="n n{i}"/>')
        parts.append(f'<text x="{x + nw/2}" y="{ny + 27}" class="m" font-size="13" fill="{t["body"]}" '
                     f'text-anchor="middle" letter-spacing="1">{name}</text>')
        if i < len(nodes) - 1:
            a, b = x + nw, x + nw + gap
            parts.append(f'<path d="M{a} {ny+22} H{b}" stroke="{t["border"]}" stroke-width="2"/>')
            parts.append(f'<circle r="3" fill="{t["accent"]}"><animateMotion dur="1s" '
                         f'begin="-{i*0.25:.2f}s" repeatCount="indefinite" path="M{a} {ny+22} H{b}"/></circle>')
    pipe = "".join(parts)
    css = f""".n {{ animation: lit 3.2s ease-in-out infinite; }}
    .n1 {{ animation-delay: .8s; }} .n2 {{ animation-delay: 1.6s; }} .n3 {{ animation-delay: 2.4s; }}
    @keyframes lit {{ 0%,100% {{ stroke: {t["border"]}; }} 25% {{ stroke: {t["accent"]}; }} }}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
  {style(css)}
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="{t["surface"]}" stroke="{t["border"]}"/>
  <text x="28" y="46" class="m" font-size="14" font-weight="500" fill="{t["accent"]}" letter-spacing="1.6">{eyebrow}</text>
  <text x="28" y="88" class="s" font-size="28" font-weight="600" fill="{t["text"]}" letter-spacing="-.4">{title}</text>
  {d}
  {"".join(st)}
  <text x="{x0}" y="{ny - 18}" class="m" font-size="12" fill="{t["faint"]}" letter-spacing="1">TCP STREAM · ETL · COLUMNAR STORE · LIVE MAP</text>
  {pipe}
  <path d="M28 252 H{w-28}" stroke="{t["border"]}"/>
  <text x="28" y="280" class="m" font-size="14" fill="{t["faint"]}">Role: <tspan fill="{t["body"]}">{role}</tspan></text>
  <text x="{w-28}" y="280" class="s" font-size="15" font-weight="600" fill="{t["accent"]}" text-anchor="end">{cta}</text>
</svg>
"""


def main():
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        files = {
            "header": header(t),
            "ocean-guard": featured(t, "NEWEST · STREAMING ETL", "Ocean Guard · IUU fishing detection",
                                    ["Live AIS from a Rust simulator, validated and geofenced",
                                     "with H3 in Polars, then checked for IUU in DuckDB."],
                                    [("500", "vessels simulated"), ("8/8", "scenarios pass"), ("H3 r9", "~0.5 km geofence")],
                                    "Solo project: ETL, detection, dashboard",
                                    ["RUST SIM", "POLARS", "DUCKDB", "STREAMLIT"], "View on GitHub →"),
            "nautilus": project(t, "PIPELINE · POSTGIS", "Nautilus · vessel monitoring",
                                ["VMS signals (UDP/NMEA) through ETL into PostGIS,",
                                 "then served to a dashboard and a mobile app."],
                                [("~50", "vessels tracked"), ("4.8K", "positions / day"), ("15+", "tables · 8 domains")],
                                "Data design, ETL, backend"),
            "lexinus": project(t, "DATA PRODUCT", "Lexinus · spaced repetition",
                               ["Cards, append-only review events, and scheduling:",
                                "a learning product built on a clean event model."],
                               [("2K+", "words by topic"), ("A1–C1", "CEFR levels"), ("SRS", "review scheduling")],
                               "Data model, full product"),
        }
        for key, svg in files.items():
            (out / f"{key}-{name}.svg").write_text(svg, encoding="utf-8")
    print("written to", out)


if __name__ == "__main__":
    main()
