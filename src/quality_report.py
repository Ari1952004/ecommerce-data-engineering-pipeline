
import json
from pathlib import Path
from datetime import datetime


PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)


def generate_quality_report(checks):

    passed = sum(1 for result in checks.values() if result)
    failed = len(checks) - passed

    report = {
        "report_generated_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "total_checks": len(checks),
        "passed_checks": passed,
        "failed_checks": failed,
        "overall_status": "PASSED" if failed == 0 else "FAILED",
        "checks": {
            name: "PASS" if result else "FAIL"
            for name, result in checks.items()
        }
    }

    report_file = REPORT_DIR / (
        f"quality_report_{datetime.now():%Y%m%d_%H%M%S}.json"
    )

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== QUALITY REPORT ==========")
    print("Total checks:", len(checks))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Overall status:", report["overall_status"])
    print("Report saved:", report_file)

    return report
