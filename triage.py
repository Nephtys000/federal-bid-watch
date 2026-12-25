"""Sort BidWindow report JSON from stdin. No network, credentials or paid calls."""
from datetime import datetime, timezone
import json
import sys

def utc(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Missing UTC offset")
    return dt.astimezone(timezone.utc)

def review(payload, now):
    rows = payload if isinstance(payload, list) else payload["rows"]
    if not isinstance(rows, list):
        raise ValueError("Expected a row array")
    result = []
    for row in rows:
        kind = row.get("change")
        if kind == "Unchanged":
            continue
        priority, reason, due = 3, "Verify status manually", None
        try:
            if kind not in {"Initial", "New to screen", "Revised", "Due sooner", "Extended"} or row.get("status") != "Verify on SAM.gov":
                raise ValueError()
            due = utc(row["deadlineUTC"])
            old = utc(row["previousDeadline"]) if row.get("previousDeadline") else None
            if due <= now:
                reason = "Past sample deadline"
            elif old and due < old:
                priority, reason = 0, "Earlier by " + str(old - due)
            elif kind == "Due sooner":
                reason = "Check prior date"
            elif kind == "Extended" or (old and due > old):
                priority, reason = 2, "Check extension"
            else:
                priority, reason = 1, kind
        except (ValueError, KeyError, TypeError, AttributeError):
            pass
        result.append(dict(priority=priority, action=reason, department=row.get("department"),
                           solicitation=row.get("solicitation"), deadlineUTC=due.isoformat() if due else None,
                           change=kind, url=row.get("url")))
    return sorted(result, key=lambda x: (x["priority"], x["deadlineUTC"] or ""))

if __name__ == "__main__":
    now = utc(sys.argv[1]) if len(sys.argv) > 1 else datetime.now(timezone.utc)
    json.dump(review(json.load(sys.stdin), now), sys.stdout, indent=2)
