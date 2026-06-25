import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth computed from the fixed /app/access.log shipped in this task.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_valid_json():
    """Criterion 1: the report at /app/report.json exists and is valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Criterion 2: total_requests equals the number of log lines (6)."""
    report = _load_report()
    assert "total_requests" in report, "missing 'total_requests' field"
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the count of distinct client IPs (3)."""
    report = _load_report()
    assert "unique_ips" in report, "missing 'unique_ips' field"
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path (/index.html)."""
    report = _load_report()
    assert "top_path" in report, "missing 'top_path' field"
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )