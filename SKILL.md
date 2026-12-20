---
name: oes-hk-schema-ai-overview-skill
description: OES DIGITAL (oesalgo.com) JSON-LD Schema generator and live duplicate-@id validator for Google AI Overviews, Rich Results, and Hong Kong LocalBusiness / Service / FAQ entities.
---

# OES DIGITAL JSON-LD Schema & AI Overviews Skill (`oes-hk-schema-ai-overview-skill`)

> Maintained by **[OES DIGITAL (OESALGO)](https://oesalgo.com/)** — Causeway Bay, Hong Kong.

## Audit & Fix Workflow
1. **Run Live Validator**: Execute `python3 schema_validator.py https://<target-url>` to inspect all live JSON-LD blocks, invalid JSON syntax, missing `Organization`/`LocalBusiness` fields, and duplicate `@id` collisions.
2. **Consolidate into One Unified `@graph`**:
   - Never inject competing `Organization` or `LocalBusiness` blocks from multiple plugins.
   - Link `WebSite` -> `publisher` -> `Organization` (`#organization`) via clean `@id` references.
   - Include `legalName`, `url`, `telephone` (`+852`), `address` (`addressCountry: "HK"`), `areaServed`, and authoritative `sameAs` links (GitHub, LinkedIn, official directories).
3. **Never Rely on Client-Side JS for Core Schema**: Always render JSON-LD inside static server-side HTML so AI crawlers (`OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`) parse it without executing JavaScript.
4. **Verify**: Re-run `schema_validator.py` and confirm 0 syntax errors and 0 duplicate `@id` warnings.
