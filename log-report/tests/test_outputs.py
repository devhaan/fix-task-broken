from pathlib import Path
import json

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def test_report_exists():
    """Verifies: Save the report to /app/report.json."""
    assert REPORT.exists()


def test_report_valid_json():
    """Verifies: The output file must contain valid JSON only."""
    load_report()


def test_report_is_object():
    """Verifies: The JSON value must be an object."""
    assert isinstance(load_report(), dict)


def test_report_exact_keys():
    """Verifies: The JSON object contains exactly the required keys."""
    assert set(load_report().keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
        "top_ip",
        "method_counts",
        "status_counts",
        "bytes_sent",
        "top_status",
    }


def test_total_requests():
    """Verifies: total_requests is the number of non-empty log entries."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Verifies: unique_ips is the number of distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Verifies: top_path is the most frequent request path, with lexical tie-breaking."""
    assert load_report()["top_path"] == "/index.html"


def test_top_ip():
    """Verifies: top_ip is the most frequent client IP, with lexical tie-breaking."""
    assert load_report()["top_ip"] == "10.0.0.5"


def test_method_counts():
    """Verifies: method_counts maps HTTP methods to request counts."""
    assert load_report()["method_counts"] == {
        "GET": 5,
        "POST": 1,
    }


def test_status_counts():
    """Verifies: status_counts maps status-code strings to response counts."""
    assert load_report()["status_counts"] == {
        "200": 5,
        "401": 1,
    }


def test_bytes_sent():
    """Verifies: bytes_sent is the sum of response-size fields."""
    assert load_report()["bytes_sent"] == 4160


def test_top_status():
    """Verifies: top_status is the most frequent HTTP status, with lexical tie-breaking."""
    assert load_report()["top_status"] == "200"


def test_required_value_types():
    """Verifies: Each required field has the type specified in the instruction."""
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)
    assert isinstance(report["top_ip"], str)
    assert isinstance(report["method_counts"], dict)
    assert isinstance(report["status_counts"], dict)
    assert isinstance(report["bytes_sent"], int)
    assert isinstance(report["top_status"], str)
