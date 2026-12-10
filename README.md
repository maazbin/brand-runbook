<p align="center"><img src="docs/images/hero.svg" alt="Brand Runbook — Describe the business. Get the brand back." width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/status-prototype%20v0.1-14b8a6?style=flat-square" alt="Prototype"><img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-334155?style=flat-square" alt="Agent Skills"><img src="https://img.shields.io/badge/paid%20API-not%20required-14b8a6?style=flat-square" alt="No paid API required"></p>

<p align="center"><a href="#quick-start">Quick start</a> · <a href="#what-you-get">Deliverables</a> · <a href="#how-it-works">Workflow</a> · <a href="#the-runbook-ecosystem">Ecosystem</a></p>

## A brand is more than a logo.

Give your coding agent a business brief. Turn it into a reusable identity system, editable marketing materials and a consistent visual language for your website and content.

> Build a brand for a bilingual health education platform. Make it approachable, credible and easy to reuse across web and social media.

![Illustrative SehatSimple brand kit](docs/images/brand-kit.svg)

*Illustrative layout using the included SehatSimple example palette; not a screenshot of the current renderer.*

## What you get

| Identity | Production | Handoff |
| --- | --- | --- |
| Brand strategy and voice | Editable SVG concept mark | Shared `brand.json` |
| Color and typography | Social card and stationery HTML previews | CSS design tokens |
| Brand guidelines | Local preview page | Creative brief for downstream agents |

## How it works

```mermaid
flowchart LR
 A[Business brief] --> B[Identity directions]
 B --> C[Human review]
 C --> D[brand.json]
 D --> E[Editable assets]
 D --> F[Website tokens]
 D --> G[Creative brief]
```

## Quick start

Requires Python 3; the included renderer uses the standard library.

```bash
git clone https://github.com/maazbin/brand-runbook.git
cd brand-runbook
python skills/brand-runbook/scripts/render.py examples/sehat-simple
```

Open `examples/sehat-simple/brand-assets/preview.html` in your browser. The renderer writes SVG, CSS, HTML and Markdown files locally.

### Use with your agent

```text
Use https://github.com/maazbin/brand-runbook.
Read skills/brand-runbook/SKILL.md.
Create two brand directions for my business, then render the selected
direction into editable assets. Keep costs at zero and flag assumptions.
```

Install the [skill directory](skills/brand-runbook/) in your agent's supported skills location. See the [brand contract](skills/brand-runbook/references/brand-contract.md) and [example input](examples/sehat-simple/brand.json).

## The Runbook ecosystem

| Project | Purpose |
| --- | --- |
| [Runbook Studio](https://github.com/maazbin/runbook-studio) | Research, build, launch and grow |
| **Brand Runbook** | Establish the identity |
| [Creator Runbook](https://github.com/maazbin/creator-runbook) | Produce films and platform content |

## Project status

This is an early prototype. The renderer uses a fixed concept-mark template, not bespoke logo generation. Professional print exports, advanced layouts, visual RTL testing and end-to-end Creator integration remain future work. Review originality, accessibility and licensing before publishing.

<p align="center"><strong>Build once. Stay consistent everywhere.</strong><br>Made by <a href="https://github.com/maazbin">Maaz</a>.</p>
