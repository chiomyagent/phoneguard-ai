from .models import AppProfile, Finding, RiskLevel

CONTACTS = {"READ_CONTACTS", "WRITE_CONTACTS", "GET_ACCOUNTS"}
SMS = {"READ_SMS", "RECEIVE_SMS", "SEND_SMS", "READ_CELL_BROADCASTS"}
PHONE = {"READ_PHONE_STATE", "READ_PHONE_NUMBERS", "CALL_PHONE", "READ_CALL_LOG", "WRITE_CALL_LOG"}
LOCATION = {"ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ACCESS_BACKGROUND_LOCATION"}
MEDIA = {"CAMERA", "RECORD_AUDIO"}

LOW_TRUST_CATEGORIES = {"loan", "finance", "apk", "unknown", "cleaner", "utility"}
SENSITIVE_SPECIAL_ACCESS = {
    "accessibility_service": "Accessibility Service can read screen content and automate taps.",
    "draw_over_other_apps": "Overlay permission can place phishing screens above other apps.",
    "notification_access": "Notification access can read OTPs and private messages.",
    "install_unknown_apps": "Install unknown apps can enable sideloading additional APKs.",
    "device_admin": "Device admin can make uninstalling harder and control device policies.",
}


def evaluate_rules(app: AppProfile) -> list[Finding]:
    perms = {p.upper() for p in app.permissions}
    special = {s.lower() for s in app.special_access}
    category = app.category.lower()
    findings: list[Finding] = []

    combo_evidence = sorted((perms & CONTACTS) | (perms & SMS) | (perms & PHONE))
    if (perms & CONTACTS) and (perms & SMS) and (perms & PHONE):
        findings.append(Finding(
            title="High-risk permission combo: contacts + SMS + phone/call logs",
            severity=RiskLevel.CRITICAL,
            points=45,
            explanation="This combination is commonly abused by scam, loan, and spyware apps to harvest contacts, intercept messages, and map phone activity.",
            evidence=combo_evidence,
        ))
    elif len(combo_evidence) >= 2:
        findings.append(Finding(
            title="Multiple identity/communication permissions requested",
            severity=RiskLevel.HIGH,
            points=25,
            explanation="The app requests several sensitive communication permissions. This should match a clear user-facing feature.",
            evidence=combo_evidence,
        ))

    for access, explanation in SENSITIVE_SPECIAL_ACCESS.items():
        if access in special:
            severity = RiskLevel.CRITICAL if access in {"accessibility_service", "device_admin"} else RiskLevel.HIGH
            findings.append(Finding(
                title=f"Special access requested: {access.replace('_', ' ')}",
                severity=severity,
                points=30 if severity == RiskLevel.CRITICAL else 20,
                explanation=explanation,
                evidence=[access],
            ))

    if app.source.lower() in {"unknown_source", "sideloaded", "apk"}:
        findings.append(Finding(
            title="App installed from unknown source / sideloaded APK",
            severity=RiskLevel.HIGH,
            points=25,
            explanation="Sideloaded APKs bypass normal app-store review. Treat as higher risk unless the developer and checksum are verified.",
            evidence=[app.source],
        ))

    unrelated_media = sorted(perms & MEDIA)
    if unrelated_media and category in {"flashlight", "calculator", "wallpaper", "keyboard", "cleaner"}:
        findings.append(Finding(
            title="Camera/microphone requested by an unrelated app category",
            severity=RiskLevel.HIGH,
            points=22,
            explanation="This app category usually does not need camera or microphone access for core functionality.",
            evidence=unrelated_media,
        ))

    if "ACCESS_BACKGROUND_LOCATION" in perms:
        findings.append(Finding(
            title="Background location access requested",
            severity=RiskLevel.MEDIUM,
            points=15,
            explanation="Background location can track the user even when the app is not open.",
            evidence=["ACCESS_BACKGROUND_LOCATION"],
        ))

    if category in LOW_TRUST_CATEGORIES and len(perms) >= 8:
        findings.append(Finding(
            title="Large permission surface for a high-risk category",
            severity=RiskLevel.MEDIUM,
            points=12,
            explanation="Apps in this category should keep permission requests minimal. A broad permission list increases privacy exposure.",
            evidence=sorted(perms)[:12],
        ))

    if not findings:
        findings.append(Finding(
            title="No major red flags detected by baseline rules",
            severity=RiskLevel.LOW,
            points=5,
            explanation="The permission set appears limited. Still verify the app source and developer reputation.",
            evidence=sorted(perms),
        ))

    return findings
