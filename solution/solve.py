import json
import re
import os
from collections import Counter

paths, ips, total = Counter(), set(), 0
log_path = os.getenv("LOG_PATH", "/environment/access.log")
with open(log_path) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

report_path = os.getenv("REPORT_PATH", "/app/report.json")
with open(report_path, "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
    )
print(f"wrote {report_path}")
