# from pathlib import Path


# def test_report_exists():
#     """The agent produced a report file."""
#     assert Path("/app/report.json").exists(), "no report.json found"


# def test_report_nonempty():
#     """The report file is not empty."""
#     assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"

import json
from pathlib import Path

def load_report():
    path = Path("/app/report.json")
    assert path.exists(), "report.json not found"
    return json.loads(path.read_text())

def test_total_requests():
    """Check success criterion 1: total_requests is correct"""
    report = load_report()

    total = 0
    with open("/app/access.log") as f:
        for line in f:
            if line.strip():
                total += 1

    assert report["total_requests"] == total


def test_unique_ips():
    """Check success criterion 2: unique_ips is correct"""
    report = load_report()

    ips = set()
    with open("/app/access.log") as f:
        for line in f:
            if line.strip():
                ips.add(line.split()[0])

    assert report["unique_ips"] == len(ips)


def test_top_path():
    """Check success criterion 3: top_path is correct"""
    import re
    from collections import Counter

    report = load_report()

    paths = Counter()
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    expected = paths.most_common(1)[0][0]
    assert report["top_path"] == expected