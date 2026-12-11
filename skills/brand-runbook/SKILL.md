---
name: brand-runbook
description: Create or refresh brand strategy, visual identity, editable marketing assets and a shared design contract for websites and Creator Runbook. Use for business briefs, rebranding and multilingual brand kits.
---

# Brand Runbook

When preparing a creator series, carry approved recurring editorial choices through the optional `creator_direction` field. Reopen the generated creative brief and check that the production agent can recover the preferences from it. See [brand contract](references/brand-contract.md).

Read the business brief or business.json and existing brand assets. Ask only for missing essential constraints. Propose two distinct directions with rationale, then obtain approval or mark the selected direction provisional. Create brand.json using references/brand-contract.md. Choose accessible colors, licensed fonts and original vector geometry; do not claim trademark clearance. Generate assets with `python scripts/render.py PROJECT` from the skill directory. Inspect SVG and HTML previews, check text fit and contrast, and iterate. For Urdu or other RTL text use HTML direction and a locally available suitable font; verify shaping visually. Deliver editable assets, CSS tokens, guidelines and creative-brief.md. Keep image generation optional and never require a paid API.
