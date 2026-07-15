import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: The agent must create /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json was not created"


def test_report_schema():
    """Success criterion 2: report.json must be valid JSON with required fields."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_report_values():
    """Success criterion 3: report.json values must match the access log summary."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"