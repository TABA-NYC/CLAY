# CLAY

A design system with a working token pipeline from Figma variables to production CSS.

Designed and maintained by [Tyler Pruyn](https://github.com/TABA-NYC). The Figma library and this repo share one source of truth: the Figma variable collections. Everything in `tokens/` is generated from them.

## What this is

CLAY started as a Figma component library: 14 component sets, 574 icons, roughly 150 bound variables, every color WCAG AA verified with math before it entered the file. This repo is its export path into code, because a design system with no code connection is only a picture of a product.

**Four themes from one semantic layer.** Every component in Figma is bound to semantic tokens (`bg/action/primary/default`, `text/link`, `border/focus`), which alias primitive ramps differently per mode: `light`, `dark`, `clay`, and `clay-dark`. The same structure compiles to CSS custom properties, with themes switched by a single `data-theme` attribute:

```html
<html data-theme="clay-dark">
```

```css
.button-primary {
  background: var(--bg-action-primary-default); /* teal in light/dark, terracotta in clay themes */
  color: var(--text-on-action);
  border-radius: var(--radius-input);
}
```

## Repo layout

```
tokens/
  clay.tokens.json   source of truth in code, exported from the Figma variables API
  build.py           compiles the JSON to CSS custom properties
  clay.css           generated output: primitives + 4 theme blocks + density modes
docs/
  index.html         live demo: swatches, type, components, theme switcher
CLAUDE.md            working log and standing rules for AI-assisted sessions in this repo
```

## The pipeline

1. Design decisions happen in Figma. Variables are the contract: primitives (raw ramps) → semantic (role tokens, 4 modes) → components.
2. An export script reads the variable collections through the Figma API and writes `clay.tokens.json`, preserving both the alias (`color/teal/500`) and the resolved value per theme.
3. `build.py` compiles the JSON to `clay.css`. Semantic tokens compile as `var()` references to primitives, so the alias chain is preserved in code, not flattened.
4. Consumers (this demo, my portfolio site) import one stylesheet and get all four themes and both density modes.

Regeneration is one command: re-export, `python3 tokens/build.py`, commit. The CSS is never edited by hand.

## Notes

- Accessibility: text/background pairings were verified against WCAG 2.2 AA before entering the system, including the trap cases (the clay primary at `#BD5533` exists because the original `#C25A36` missed 4.5:1 with white text by a hair).
- Icons are Heroicons (MIT), restyled to a 2px stroke system and rebuilt as components.
- Type: Inter for UI, PP Editorial New for display (licensed separately, not included in this repo).

MIT licensed. The design thinking behind it is documented in the case study on my portfolio.
