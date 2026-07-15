import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_criterion_1_report_written_as_json():
    """Criterion 1 (instruction.md): a JSON object is saved to /app/report.json."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_criterion_2_total_requests():
    """Criterion 2 (instruction.md): total_requests equals the number of log lines in access.log."""
    report = _load_report()
    assert "total_requests" in report, "report.json missing 'total_requests'"
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {report['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """Criterion 3 (instruction.md): unique_ips equals the count of distinct client IPs."""
    report = _load_report()
    assert "unique_ips" in report, "report.json missing 'unique_ips'"
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report['unique_ips']}"
    )


def test_criterion_4_top_path():
    """Criterion 4 (instruction.md): top_path equals the single most-requested path."""
    report = _load_report()
    assert "top_path" in report, "report.json missing 'top_path'"
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report['top_path']!r}"
    )
