"""Build the sheet's figure from 2026_12_04_tier_measure.json (never from typed numbers).

Run from the repository root, after 2026_12_04_tier_measure.py:
    python3 docs/extra/discussion/evidence_tier_review/evidence/2026_12_04_figure.py

Writes 2026_12_04_figure_fragment.html (the widget shown in chat on 4 Dec 2026). The standalone page and the PNG are
made from it with the visual-recap keep_illustration.py script and headless Chrome; the commands are in the README
of this folder's evidence section.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
m = json.loads((HERE / "2026_12_04_tier_measure.json").read_text())
parts = m["parts_live_and_reused"]
solar = m["value_share_by_weaker_tier"]["solar"]

COL = {"T2": "#1D9E75", "T3": "#BA7517", "T4": "#D85A30", "no_curve": "#888780", "not_named_or_modifier": "var(--bg-neutral)"}
ORDER = ["T2", "T3", "T4", "no_curve", "not_named_or_modifier"]
HAZ = [("hail", "Hail"), ("flood", "Flood"), ("hurricane_wind", "Hurricane wind"), ("convective_wind", "Convective wind"),
       ("wildfire", "Wildfire")]


def tile(label: str, value: int) -> str:
    return (f'<div style="background:var(--bg-neutral);border-radius:var(--radius);padding:1rem"><div style="font-size:13px;'
            f'color:var(--text-secondary)">{label}</div><div style="font-size:24px;font-weight:500">{value}</div></div>')


shape = parts["shape"]
top = max(shape.values()) or 1
rows = [("T1", "field-calibrated", "[S] sourced"), ("T2", "published", "[S] sourced"),
        ("T3", "borrowed (proxy)", "[D] derived"), ("T4", "our judgment", "[A] assumption")]
html = ['<div style="padding:0.5rem 0 0">',
        '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin-bottom:1.25rem">',
        tile("Live or reused curve parts", parts["n"]), tile("Shape T1 field-calibrated", shape["T1"]),
        tile("Shape T2 published", shape["T2"]), tile("Shape T4 our judgment", shape["T4"]), '</div>',
        '<div style="font-size:13px;color:var(--text-secondary);margin-bottom:8px">Repository tier → dashboard word → '
        'platform tag (proposed) · live parts by shape tier</div>',
        '<div style="display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1.2fr) minmax(0,1fr) minmax(0,2fr);'
        'gap:6px 12px;font-size:13px;align-items:center;margin-bottom:1.5rem">']
for code, word, tag in rows:
    n = shape[code]
    bar = (f'<div style="height:12px;width:{round(85 * n / top)}%;background:{COL.get(code, "#888780")};border-radius:2px"></div>'
           if n else '<div style="height:12px;width:2px;background:var(--border)"></div>')
    html.append(f'<div style="font-family:var(--font-mono)">{code}</div><div>{word}</div><div>{tag}</div>'
                f'<div style="display:flex;align-items:center;gap:8px">{bar}<span style="color:var(--text-secondary)">{n}</span></div>')
html.append('</div>')
html.append('<div style="font-size:13px;color:var(--text-secondary);margin-bottom:8px">Solar farm: share of plant value by '
            'the weaker of shape and cost tier</div>')
html.append('<div style="display:grid;grid-template-columns:110px minmax(0,1fr);gap:8px 12px;font-size:13px;align-items:center">')
for slug, label in HAZ:
    segs = "".join(f'<div style="width:{round(100 * solar[slug].get(k, 0))}%;background:{COL[k]}"></div>'
                   for k in ORDER if solar[slug].get(k, 0) > 0.004)
    html.append(f'<div>{label}</div><div style="display:flex;height:18px;border-radius:3px;overflow:hidden">{segs}</div>')
html.append('</div>')
legend = [("T2", "T2 published"), ("T3", "T3 borrowed"), ("T4", "T4 our judgment"), ("no_curve", "named, no curve yet"),
          ("not_named_or_modifier", "not named or takes others' damage")]
html.append('<div style="display:flex;flex-wrap:wrap;gap:14px;font-size:12px;color:var(--text-secondary);margin-top:12px">')
for k, label in legend:
    edge = "border:0.5px solid var(--text-muted);" if k == "not_named_or_modifier" else ""
    html.append(f'<span><span style="display:inline-block;width:10px;height:10px;background:{COL[k]};{edge}border-radius:2px;'
                f'margin-right:5px"></span>{label}</span>')
html.append('</div></div>')

(HERE / "2026_12_04_figure_fragment.html").write_text("\n".join(html) + "\n")
print("wrote", HERE / "2026_12_04_figure_fragment.html")
