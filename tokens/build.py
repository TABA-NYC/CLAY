#!/usr/bin/env python3
"""CLAY token build: clay.tokens.json -> clay.css.
Run from the tokens/ directory: python3 build.py
The JSON is the source of truth (itself generated from Figma variables). Never hand-edit clay.css.
"""
import json, pathlib

src = pathlib.Path(__file__).parent / "clay.tokens.json"
out = pathlib.Path(__file__).parent / "clay.css"
data = json.loads(src.read_text())

def css_name(*parts):
    return "--" + "-".join(p.replace("/", "-") for p in parts)

lines = []
lines.append(f"/* CLAY design tokens v{data['$meta']['version']} — generated {data['$meta']['generated']} from {data['$meta']['source']} */")
lines.append("/* GENERATED FILE. Edit clay.tokens.json (or better, the Figma variables) and re-run build.py. */\n")

# Primitives
lines.append(":root {")
for fam, steps in data["primitives"]["color"].items():
    for step, hexval in steps.items():
        lines.append(f"  {css_name('color', fam, step)}: {hexval};")
for group, unit in (("space", "px"), ("radius", "px"), ("font-size", "px"), ("line-height", "px")):
    for k, v in data["primitives"][group].items():
        lines.append(f"  {css_name(group, k)}: {v}{unit};")
lines.append(f"  --font-ui: \"{data['primitives']['font']['ui']}\", system-ui, sans-serif;")
lines.append(f"  --font-display: \"{data['primitives']['font']['display']}\", Georgia, serif;")
lines.append(f"  --font-mono: \"{data['primitives']['font']['mono']}\", ui-monospace, monospace;")
lines.append("}\n")

# Semantic per theme; light is the :root default
themes = {"light": ":root", "dark": '[data-theme="dark"]', "clay": '[data-theme="clay"]', "clay-dark": '[data-theme="clay-dark"]'}
for theme, selector in themes.items():
    lines.append(f"{selector} {{")
    if theme != "light":
        lines.append("  color-scheme: " + ("dark" if "dark" in theme else "light") + ";")
    for name, modes in data["semantic"].items():
        entry = modes[theme]
        if "alias" in entry:
            ref = f"var({css_name(entry['alias'])})"
        else:
            ref = entry["value"]
        lines.append(f"  {css_name(name)}: {ref};")
    lines.append("}\n")

# Density; comfortable is the default
lines.append(":root, [data-density=\"comfortable\"] {")
for name, modes in data["density"].items():
    lines.append(f"  {css_name(name)}: {modes['comfortable']}px;")
lines.append("}\n")
lines.append("[data-density=\"compact\"] {")
for name, modes in data["density"].items():
    lines.append(f"  {css_name(name)}: {modes['compact']}px;")
lines.append("}")

css = "\n".join(lines) + "\n"
out.write_text(css)
# mirror into docs/ so the demo page works standalone (and on GitHub Pages with /docs as root)
docs_copy = pathlib.Path(__file__).parent.parent / "docs" / "clay.css"
docs_copy.parent.mkdir(exist_ok=True)
docs_copy.write_text(css)
counts = (len([1 for f in data['primitives']['color'].values() for _ in f]),
          len(data['semantic']), len(data['density']))
print(f"clay.css written (+docs copy): {counts[0]} color primitives, {counts[1]} semantic tokens x 4 themes, {counts[2]} density vars")
