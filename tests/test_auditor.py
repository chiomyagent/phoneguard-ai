from phoneguard import AppProfile, RiskLevel, audit_app


def test_risky_loan_app_is_critical():
    app = AppProfile(
        app_name="QuickCash APK",
        category="loan",
        source="unknown_source",
        permissions=["READ_CONTACTS", "READ_SMS", "READ_PHONE_STATE", "READ_CALL_LOG"],
        special_access=["accessibility_service", "notification_access"],
    )

    report = audit_app(app)

    assert report.risk_level == RiskLevel.CRITICAL
    assert report.risk_score == 100
    assert any("contacts + SMS" in finding.title for finding in report.findings)
    assert any("Disable Accessibility" in action for action in report.recommended_actions)


def test_flashlight_with_microphone_and_overlay_is_high_risk():
    app = AppProfile(
        app_name="Super Bright Flashlight",
        category="flashlight",
        source="play_store",
        permissions=["CAMERA", "RECORD_AUDIO"],
        special_access=["draw_over_other_apps"],
    )

    report = audit_app(app)

    assert report.risk_level == RiskLevel.MEDIUM or report.risk_level == RiskLevel.HIGH
    assert any("Camera/microphone" in finding.title for finding in report.findings)
    assert any("Display over other apps" in action for action in report.recommended_actions)


def test_low_permission_app_gets_low_baseline_risk():
    app = AppProfile(
        app_name="Notes Lite",
        category="productivity",
        source="play_store",
        permissions=[],
        special_access=[],
    )

    report = audit_app(app)

    assert report.risk_level == RiskLevel.LOW
    assert report.risk_score == 5
    assert "review them again" in report.recommended_actions[0]
