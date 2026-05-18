# PhoneGuard AI

Smartphone Privacy & Permission Auditor powered by rules + optional MiMo/OpenAI-compatible reasoning.

PhoneGuard AI helps smartphone users understand whether an app's permissions are normal, risky, or suspicious. It is designed for Android/MIUI/HyperOS users who often see permission prompts but do not know what they mean.

## Problem

Malicious or abusive mobile apps often hide behind normal-looking names while asking for dangerous permissions:

- SMS, contacts, and call logs for loan/scam apps
- Accessibility Service for APKs that can read screens or automate taps
- Overlay permission for phishing screens
- Notification access for OTP interception
- Microphone/camera/location access when unrelated to the app's purpose
- Unknown-source APK installs outside Play Store

Most users need practical guidance, not raw Android permission names.

## What it does

Given app metadata and permissions, PhoneGuard AI returns:

- Risk score from 0-100
- Risk level: SAFE, LOW, MEDIUM, HIGH, CRITICAL
- Red flags with plain-English explanations
- Recommended actions for Android/MIUI/HyperOS
- Optional MiMo-enhanced narrative report

## Quick demo

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m phoneguard.cli examples/risky_loan_app.json
```

Example output:

```text
App: QuickCash APK
Risk: CRITICAL (100/100)

Red flags:
- High-risk permission combo: contacts + sms + phone/call logs
- Accessibility Service requested by an app category that rarely needs it
- App installed from unknown source / sideloaded APK

Recommended actions:
- Revoke SMS, Contacts, Phone, and Call Log permissions unless absolutely required.
- Disable Accessibility Service for this app.
- Uninstall the APK if it is not from a trusted source.
```

## MiMo integration

The MVP works offline with a deterministic rule engine. If `MIMO_API_KEY` is set, the project can call a MiMo/OpenAI-compatible chat endpoint to turn rule findings into user-friendly explanations.

See `docs/mimo-credit-proposal.md` for the API credit proposal.

## Repo structure

```text
phoneguard-ai/
├── examples/                 # Demo app-permission inputs
├── src/phoneguard/            # CLI + risk engine
├── tests/                     # Pytest suite
├── docs/                      # Architecture + MiMo proposal
└── reports/                   # Sample report output
```

## Disclaimer

PhoneGuard AI is an educational privacy helper. It does not replace professional malware analysis or official app-store review.
