# Repository Map

This file maps every tracked file to its purpose and shows how the pieces connect. Use it as the codebase graph for Rhasan2026/Rhasan2026.

## Files

| File | Kind | Purpose | Consumed by |
|---|---|---|---|
| `README.md` | GitHub profile entry | Hero, status badges, sections, stats block, accordions; the only surface GitHub renders on the profile | rendered on the GitHub profile |
| `assets/header-steampunk-2027.svg` | Static SVG | Cyber-Steampunk 2027 hero (obsidian/copper palette, Nixie glow filter) | `README.md` hero |
| `assets/architecture.svg` | Static SVG | Horizontal 2-tier system architecture (client, edge, UI, core, database, LLM gateway) | `README.md` Architecture |
| `assets/footer.svg` | Static SVG | Footer identity strip (name, tagline, contact line) | `README.md` footer |
| `assets/github-stats.svg` | Static SVG | Self-reported service stats (20+ apps, 26+ models, +$490, 60-day free maintenance) | `README.md` hi section, `tests/test_ranking_content.py` |
| `assets/top-languages.svg` | Static SVG | Core stack share bars (TypeScript, Python, JavaScript, HTML/CSS, Other) | `README.md` stats block, `scripts/update-readme-stats.mjs` |
| `assets/snake.svg` | Static SVG | Contribution snake (light) | `README.md` Skills and Activity, `.github/workflows/snake.yml` |
| `assets/snake-dark.svg` | Static SVG | Contribution snake (dark) | `README.md` Skills and Activity, `.github/workflows/snake.yml` |
| `.github/workflows/tests.yml` | Workflow | Runs the Python unittest suite on push and pull request | CI |
| `.github/workflows/update-readme.yml` | Workflow | Regenerates the stats block in `README.md` using the Node script | CI |
| `.github/workflows/snake.yml` | Workflow | Regenerates contribution snake SVGs with the copper palette | CI |
| `scripts/update-readme-stats.mjs` | Node script | Idempotent rewriter of the `<!-- STATS:START -->` block in `README.md`; keeps badge URLs and copper colors in sync | `.github/workflows/update-readme.yml` |
| `tests/test_profile_content.py` | Python test | Locks README content invariants: required phrases, forbidden fake data, no invisible SEO markup | CI (via `tests.yml`) |
| `tests/test_profile_header.py` | Python test | Locks the steampunk header SVG identity and text content | CI |
| `tests/test_profile_footer.py` | Python test | Locks the footer SVG identity and text content | CI |
| `tests/test_ranking_content.py` | Python test | Locks breadcrumb anchors, asset existence, stats SVG honesty, playbook presence | CI |
| `docs/ranking/chirirbandar-global-seo-playbook.md` | Playbook doc | GBP/local plus global ranking playbook: search phrases, services, Q&A, reviews, citations | referenced by tests as a required doc |
| `.gitignore` | Config | Ignores worktree dirs, the CV PDF, Python caches, and local agent folders | repo hygiene |

## Edges

- `README.md` references: `assets/header-steampunk-2027.svg`, `assets/github-stats.svg`, `assets/top-languages.svg`, `assets/architecture.svg`, `assets/footer.svg`, `assets/snake.svg`, `assets/snake-dark.svg`
- `scripts/update-readme-stats.mjs` rewrites the stats block inside `README.md`
- `.github/workflows/update-readme.yml` runs `scripts/update-readme-stats.mjs`
- `.github/workflows/snake.yml` rewrites `assets/snake.svg` and `assets/snake-dark.svg` with theme query parameters
- Tests read: `README.md`, the SVG assets, the playbook doc, and `tests.yml`
- The playbook doc is independent of the README

## Invariants

- No em dash in user-facing text; tests assert its absence in README and SVG text.
- No raw `<meta>` or `<script>` in `README.md`; GitHub strips them from READMEs.
- All SVG files parse as valid XML; all badge URLs use `img.shields.io/badge/` for static badges and `img.shields.io/github/...` for live GitHub data.
- The palette is obsidian (`#090A0F`) plus brushed copper (`#78350F`, `#D97706`, `#B45309`) plus amber (`#F59E0B`).
