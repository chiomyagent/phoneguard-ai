# MiMo API Credit Proposal — PhoneGuard AI

## Project summary

PhoneGuard AI is a smartphone privacy and permission auditor for Android, MIUI, and HyperOS users. It helps non-technical users understand whether an app's requested permissions are reasonable or risky, and gives safe step-by-step actions.

## Why this matters

Smartphone users routinely approve permissions they do not understand. Scam APKs, predatory loan apps, spyware, and phishing utilities often combine SMS, contacts, phone state, accessibility, overlay, and notification access to harvest private data or intercept OTPs.

PhoneGuard AI turns technical permission data into clear, actionable privacy guidance.

## How MiMo is used

MiMo provides the reasoning and explanation layer:

- Explain why a permission is risky in user-friendly language.
- Distinguish legitimate use from suspicious use based on app category.
- Generate MIUI/HyperOS-specific mitigation steps.
- Produce multilingual guidance for smartphone users.
- Summarize complex permission combinations into a short risk report.

## MVP status

The MVP includes:

- Deterministic rule engine for baseline risk scoring.
- CLI demo with sample risky and safe app profiles.
- OpenAI-compatible MiMo client placeholder.
- Example reports and tests.

## Token usage estimate

- Basic report summary: 2K-5K tokens per audit.
- Screenshot/OCR enhanced audit: 8K-20K tokens per audit.
- Daily 1,000 audits: 5M-20M tokens/day.
- Pilot target: 30 days, 50K-200K audits depending on credit availability.

## Requested support

We request free MiMo API credits for MVP validation, testing smartphone privacy workflows, and building a public demo focused on Android/MIUI/HyperOS permission safety.
