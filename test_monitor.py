import json
import unittest
from pathlib import Path
from monitor import analyze
class MonitorTests(unittest.TestCase):
    def test_fixture(self):
        events=json.loads((Path(__file__).parent/"fixtures/events.json").read_text())
        alerts=analyze(events)
        self.assertEqual(len(alerts),3)
        self.assertEqual(alerts[0]["event_id"],"E04")
        self.assertEqual(alerts[0]["evidence_count"],3)
    def test_normal(self):
        self.assertEqual(analyze([dict(timestamp="2026-01-01",source="demo",kind="login_success",id="1")]),[])
    def test_old_failures_expire(self):
        events=[dict(timestamp=f"2026-01-01T10:0{i}:00Z",source="demo",kind="login_failed",id=str(i)) for i in range(3)]
        events.append(dict(timestamp="2026-01-01T10:30:00Z",source="demo",kind="login_success",id="end"))
        self.assertEqual(analyze(events),[])
    def test_success_resets_counter(self):
        kinds=["login_failed","login_failed","login_success","login_failed","login_success"]
        events=[dict(timestamp=f"2026-01-01T10:0{i}:00Z",source="demo",kind=k,id=str(i)) for i,k in enumerate(kinds)]
        self.assertEqual(analyze(events),[])
if __name__=="__main__":
    unittest.main()
