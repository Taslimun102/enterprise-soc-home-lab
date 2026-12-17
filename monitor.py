"""Offline analysis of synthetic JSON log records; no network access or live collection."""
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

def analyze(events):
    failures = defaultdict(deque)
    alerts = []
    def timestamp(event):
        value = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value
    for event in sorted(events, key=timestamp):
        source = event["source"]
        now = timestamp(event)
        recent = failures[source]
        while recent and now - recent[0] > timedelta(minutes=15):
            recent.popleft()
        if event["kind"] == "login_failed":
            recent.append(now)
        elif event["kind"] == "login_success":
            if len(recent) >= 3:
                alerts.append(dict(rule="Repeated authentication failures followed by success", severity="review",
                    source=source, event_id=event["id"], evidence_count=len(recent)))
            recent.clear()
        elif event["kind"] == "audit_disabled":
            alerts.append(dict(rule="Audit telemetry interrupted", severity="high", source=source, event_id=event["id"]))
        elif event["kind"] == "unexpected_admin_change":
            alerts.append(dict(rule="Privileged account change requires review", severity="review", source=source, event_id=event["id"]))
    return alerts

if __name__ == "__main__":
    events = json.loads((Path(__file__).parent / "fixtures" / "events.json").read_text())
    print(json.dumps({"dataset":"synthetic training events", "events":len(events),"alerts":analyze(events)}, indent=2))
