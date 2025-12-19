"""Simple schedule planner using a JSON file as storage."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import List, Optional


@dataclass
class Event:
    id: int
    title: str
    start: str  # ISO format
    end: Optional[str] = None
    notes: Optional[str] = None


class Planner:
    def __init__(self, storage: str | Path = "planner_store.json"):
        self.path = Path(storage)
        if not self.path.exists():
            self._write([])

    def _read(self) -> List[dict]:
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: List[dict]):
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def list_events(self) -> List[Event]:
        return [Event(**e) for e in self._read()]

    def add_event(self, title: str, start: datetime, end: Optional[datetime] = None, notes: Optional[str] = None) -> Event:
        items = self._read()
        next_id = max((e.get("id", 0) for e in items), default=0) + 1
        ev = Event(id=next_id, title=title, start=start.isoformat(), end=end.isoformat() if end else None, notes=notes)
        items.append(asdict(ev))
        self._write(items)
        return ev

    def remove_event(self, event_id: int) -> bool:
        items = self._read()
        new = [e for e in items if e.get("id") != event_id]
        if len(new) == len(items):
            return False
        self._write(new)
        return True
