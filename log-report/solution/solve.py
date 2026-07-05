import json
import re
from collections import Counter

log_pattern = re.compile(
    r'^(\S+) \S+ \S+ \[[^\]]+\] "(\S+) (\S+) [^"]+" (\d{3}) (\d+)$'
)

total_requests = 0
ips = set()
path_counts = Counter()
ip_counts = Counter()
method_counts = Counter()
status_counts = Counter()
bytes_sent = 0

with open("/app/access.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        match = log_pattern.match(line)
        if not match:
            continue

        ip, method, path, status, size = match.groups()

        total_requests += 1
        ips.add(ip)
        ip_counts[ip] += 1
        path_counts[path] += 1
        method_counts[method] += 1
        status_counts[status] += 1
        bytes_sent += int(size)


def top_with_lexical_tie_break(counter):
    max_count = max(counter.values())
    return sorted(key for key, count in counter.items() if count == max_count)[0]


report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "top_path": top_with_lexical_tie_break(path_counts),
    "top_ip": top_with_lexical_tie_break(ip_counts),
    "method_counts": dict(sorted(method_counts.items())),
    "status_counts": dict(sorted(status_counts.items())),
    "bytes_sent": bytes_sent,
    "top_status": top_with_lexical_tie_break(status_counts),
}

with open("/app/report.json", "w", encoding="utf-8") as out:
    json.dump(report, out)
