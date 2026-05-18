from .models import AppProfile, AuditReport, RiskLevel
from .rules import evaluate_rules


def score_to_level(score: int) -> RiskLevel:
    if score >= 85:
        return RiskLevel.CRITICAL
    if score >= 65:
        return RiskLevel.HIGH
    if score >= 35:
        return RiskLevel.MEDIUM
    if score >= 1:
        return RiskLevel.LOW
    return RiskLevel.SAFE


def recommended_actions_for(report_score: int, app: AppProfile) -> list[str]:
    perms = {p.upper() for p in app.permissions}
    special = {s.lower() for s in app.special_access}
    actions: list[str] = []

    if {"READ_SMS", "RECEIVE_SMS", "SEND_SMS"} & perms:
        actions.append("Revoke SMS permissions unless the app's core feature truly requires SMS.")
    if {"READ_CONTACTS", "WRITE_CONTACTS", "GET_ACCOUNTS"} & perms:
        actions.append("Revoke Contacts permissions if the app does not need contact discovery or sync.")
    if {"READ_CALL_LOG", "WRITE_CALL_LOG", "CALL_PHONE", "READ_PHONE_STATE"} & perms:
        actions.append("Revoke Phone/Call Log permissions unless the app is a trusted dialer or carrier tool.")
    if "accessibility_service" in special:
        actions.append("Disable Accessibility Service for this app unless it is a trusted assistive tool.")
    if "draw_over_other_apps" in special:
        actions.append("Disable 'Display over other apps' to reduce phishing overlay risk.")
    if "notification_access" in special:
        actions.append("Disable Notification Access if the app does not need to manage notifications.")
    if app.source.lower() in {"unknown_source", "sideloaded", "apk"}:
        actions.append("Uninstall the APK if the developer/source cannot be verified, then run Play Protect or a trusted scanner.")

    if report_score >= 65:
        actions.append("On MIUI/HyperOS: disable Autostart and restrict background activity for this app.")
        actions.append("Avoid entering OTPs, wallet seed phrases, or banking credentials while this app is installed.")
    if not actions:
        actions.append("Keep permissions minimal and review them again after each app update.")
    return actions


def audit_app(app: AppProfile) -> AuditReport:
    findings = evaluate_rules(app)
    score = min(100, sum(f.points for f in findings))
    level = score_to_level(score)
    report = AuditReport(
        app=app,
        risk_score=score,
        risk_level=level,
        findings=findings,
        recommended_actions=[],
        metadata={"engine": "rules-v0.1"},
    )
    report.recommended_actions = recommended_actions_for(score, app)
    return report
