"""Read-only, fixed-query monitoring adapter."""
import json
import math
from urllib.request import urlopen
from urllib.parse import urlencode

QUERIES = {
    "targets": "count(up)",
    "healthy": "sum(up)",
    "backup_enabled": "max(dock_backup_monitoring_enabled)",
    "backup_success": "min(dock_backup_last_run_success)",
    "backup_age": "time() - min(dock_backup_last_success_timestamp_seconds)",
}

def snapshot(base="http://prometheus:9090", opener=urlopen):
    result = {}
    for name, query in QUERIES.items():
        try:
            with opener(base.rstrip("/") + "/api/v1/query?" + urlencode({"query": query}), timeout=2) as response:
                payload = json.loads(response.read(1048577))
            if payload["status"] != "success" or payload["data"]["resultType"] != "vector":
                raise ValueError("Unexpected response")
            rows = payload["data"]["result"]
            value = float(rows[0]["value"][1]) if len(rows) == 1 else None
            result[name] = value if value is not None and math.isfinite(value) and value >= 0 else None
        except (OSError, ValueError, KeyError, TypeError, IndexError):
            result[name] = None
    return result
