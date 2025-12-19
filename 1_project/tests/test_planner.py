import tempfile
from datetime import datetime, timezone
from smart_academic_assistant.planner import Planner


def test_planner_add_list_remove(tmp_path):
    storage = tmp_path / "planner.json"
    pl = Planner(storage=storage)
    ev = pl.add_event("Test", datetime.now(timezone.utc))
    events = pl.list_events()
    assert any(e.id == ev.id for e in events)
    assert pl.remove_event(ev.id) is True
    assert pl.remove_event(9999) is False
