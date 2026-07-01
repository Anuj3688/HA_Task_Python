import json
import re
from collections import Counter


def expected_report():
    """Compute the expected report from /app/access.log."""

    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def actual_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_total_requests():
    """Success Criterion 1: Report contains the correct total request count."""
    assert actual_report()["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Success Criterion 2: Report contains the correct number of unique IPs."""
    assert actual_report()["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Success Criterion 3: Report contains the correct most-requested path."""
    assert actual_report()["top_path"] == expected_report()["top_path"]