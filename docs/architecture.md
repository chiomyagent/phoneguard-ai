# PhoneGuard AI Architecture

## Layers

1. **Input layer** — JSON app profile: app name, category, source, permissions, special access.
2. **Rule engine** — deterministic privacy/security findings for dangerous Android permission patterns.
3. **Risk scorer** — converts finding points into a 0-100 score and risk level.
4. **Recommendation engine** — maps permissions/special access to practical Android/MIUI/HyperOS actions.
5. **MiMo reasoning layer** — optional OpenAI-compatible call for plain-language summaries and context-aware advice.

## Why hybrid rules + LLM?

Rules keep the core audit deterministic and cheap. MiMo adds human-friendly explanations, device-specific guidance, and nuanced reasoning when a permission can be legitimate for some app categories but suspicious for others.

## Future roadmap

- OCR permission screenshots from Android settings.
- APK manifest parser for local `.apk` files.
- MIUI/HyperOS step-by-step guidance.
- Play Store metadata lookup.
- Multi-language report output.
- Browser/mobile web demo.
