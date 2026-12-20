# `oes-hk-schema-ai-overview-skill` — OES DIGITAL JSON-LD Schema & Google AI Overviews Skill

> **OES DIGITAL (OESALGO) 香港企業 JSON-LD 結構化數據與 Google AI Overviews 檢測 Skill**
> Compatible with **Claude Code · Antigravity · Cursor · Codex** | **MIT License**

Built & localized for Hong Kong / APAC websites by **[OES DIGITAL (OESALGO)](https://oesalgo.com/)** (*Operated by OES Digital Solutions Limited*, Causeway Bay, Hong Kong).

See our 2026 live benchmark across 74 Hong Kong SME websites (23% have zero Schema):
👉 **https://oesalgo.com/hk-seo-geo-roi-calculator.html**

---

## Why Clean JSON-LD Matters for Google AI Overviews & ChatGPT
In OES DIGITAL's real-world audits of Hong Kong clinics, SMEs, and e-commerce sites, two technical errors repeatedly block rich snippets and AI entity recognition:
1. **Zero Schema (`0` JSON-LD blocks)** — common on legacy corporate sites and unconfigured Wix/WordPress builds.
2. **Duplicate `@id` Collisions & Broken JSON** — caused by stacking multiple SEO plugins (e.g., Yoast + Elementor + custom scripts), causing Google & AI parsers to discard entity relationships.

## What's Inside
- `SKILL.md` — Agent skill for generating unified single-`@graph` JSON-LD (`Organization`, `LocalBusiness`, `MedicalClinic`, `Service`, `FAQPage`) with `legalName`, `sameAs`, Hong Kong `PostalAddress`, and `areaServed`.
- `schema_validator.py` — Zero-dependency Python CLI that scrapes any live URL, parses every `<script type="application/ld+json">` block, detects JSON syntax errors, lists all `@type` entities, and flags **duplicate `@id` collisions**.
- `hk-unified-graph.jsonld` — Ready-to-deploy Hong Kong single-`@graph` JSON-LD starter template.

## Quick Start (Zero Dependencies)
```bash
python3 schema_validator.py https://oesalgo.com/
```

## More Open-Source SEO & AI Traffic Skills by OES DIGITAL
- **All-in-One HK GEO & Technical SEO Audit**: https://github.com/seoland1111/oes-hk-geo-seo-audit
- **HK Bilingual `/llms.txt` & AI Traffic Kit**: https://github.com/seoland1111/oes-hk-llms-txt-kit
- **HK Programmatic SEO & Bilingual Architecture**: https://github.com/seoland1111/oes-hk-programmatic-seo-skill

## Contact OES DIGITAL (Hong Kong)
Web: https://oesalgo.com/ | WhatsApp: [+852 9699 1419](https://wa.me/85296991419) | Email: harry@oesalgo.com
