# CLAUDE.md — CLAY repo

Working memory and standing rules for AI-assisted sessions in this repository. Claude Code reads this file automatically at session start.

## What this repo is

The code side of the CLAY design system. Source of truth for design decisions is the Figma file (CLAY Super Library, key `ojW2B3PLp292xSbGjgGOFb`); source of truth in code is `tokens/clay.tokens.json`, generated from the Figma variables. `tokens/clay.css` is compiled output. Never hand-edit generated files; change the Figma variables (or the JSON if Figma is unavailable) and re-run `python3 tokens/build.py`.

## Conventions

- Tokens only. No literal hex values or px magic numbers in any stylesheet or component; everything references a `--token`. If a needed token is missing, that is a design-system gap: add it in Figma first, re-export, then use it.
- Themes are `data-theme` on `<html>`: unset (light), `dark`, `clay`, `clay-dark`. Density is `data-density`: unset (comfortable), `compact`. Never fork styles per theme in component code; if a component needs a theme-specific value, that is a new semantic token.
- Semantic tokens compile as `var()` references to primitives. Keep it that way; do not flatten.
- Accessibility: semantic HTML first (`<button>`, `<label>`, real inputs). Tab through anything new. Every interactive element gets a visible focus state via `--focus-ring` / `--border-focus`.
- Commits: small, present tense, one concern each.

## The mistake log (binding)

Every mistake, failure, or wrong claim in a session gets an entry here at the moment it happens, before the fix. Not at session end. Template: **Goal / What failed / Root cause / Should have / Rule.** Three entries sharing a root cause become a LAW.

### LAWS (seeded from the CLAY Figma build, Aug 2026)

1. **STOP ON BLOCK.** After a rejected or failed action, stop and reassess; never re-send a near-identical attempt.
2. **GROUND TRUTH OVER SPINNERS.** Verify completion from actual state (file contents, command output, deployed URL), never from progress UI.
3. **CLAIM BY EVIDENCE.** Nothing is called done, shipped, or included without direct evidence.
4. **REPRODUCE BEFORE THEORIZING.** Debug from the reported evidence, not the plausible theory.
5. **VERIFY IDENTITY AND OWNERSHIP FACTS** against primary sources before directing action on them.
6. **NO HAND-TRANSCRIPTION IN PIPELINES.** Data moves mechanically; end every pipeline with a verification pass.

### Entries

(none yet in this repo — first failure starts the log)
