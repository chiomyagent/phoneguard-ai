import argparse
import json
import os
from pathlib import Path
from dotenv import load_dotenv

from .auditor import audit_app
from .mimo_client import MimoClient
from .models import AppProfile


def format_report(report) -> str:
    lines = [
        f"App: {report.app.app_name}",
        f"Package: {report.app.package_name or '-'}",
        f"Risk: {report.risk_level.value} ({report.risk_score}/100)",
        "",
        "Red flags:",
    ]
    for finding in report.findings:
        lines.append(f"- [{finding.severity.value}] {finding.title}")
        lines.append(f"  {finding.explanation}")
        if finding.evidence:
            lines.append(f"  Evidence: {', '.join(finding.evidence)}")
    lines.append("")
    lines.append("Recommended actions:")
    for action in report.recommended_actions:
        lines.append(f"- {action}")
    if report.mimo_summary:
        lines.extend(["", "MiMo summary:", report.mimo_summary])
    return "\n".join(lines)


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="PhoneGuard AI smartphone permission auditor")
    parser.add_argument("input", help="Path to app profile JSON")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    parser.add_argument("--use-mimo", action="store_true", help="Use MiMo/OpenAI-compatible API for a friendly summary")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text())
    app = AppProfile.model_validate(data)
    report = audit_app(app)

    if args.use_mimo or os.getenv("PHONEGUARD_USE_MIMO", "false").lower() == "true":
        client = MimoClient()
        if client.available():
            report.mimo_summary = client.summarize_report(report.model_dump_json(indent=2))

    if args.json:
        print(report.model_dump_json(indent=2))
    else:
        print(format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
