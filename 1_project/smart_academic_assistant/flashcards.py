"""Simple spaced-repetition flashcards (SM-2 algorithm) backed by JSON storage."""
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
import json
from typing import List, Optional


@dataclass
class Card:
    id: int
    front: str
    back: str
    interval_days: int = 0
    repetitions: int = 0
    easiness: float = 2.5
    next_review: Optional[str] = None  # ISO date


class FlashcardStore:
    def __init__(self, storage: str | Path = "flashcards.json"):
        self.path = Path(storage)
        if not self.path.exists():
            self._write([])

    def _read(self) -> List[dict]:
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: List[dict]):
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_card(self, front: str, back: str) -> Card:
        items = self._read()
        next_id = max((c.get("id", 0) for c in items), default=0) + 1
        card = Card(id=next_id, front=front, back=back, next_review=datetime.now(timezone.utc).isoformat())
        items.append(asdict(card))
        self._write(items)
        return card

    def list_due(self) -> List[Card]:
        now = datetime.now(timezone.utc)
        out = []
        for c in self._read():
            nr = c.get("next_review")
            if nr is None or datetime.fromisoformat(nr) <= now:
                out.append(Card(**c))
        return out

    def update_after_review(self, card_id: int, quality: int) -> Optional[Card]:
        """Update card using SM-2. quality in 0..5"""
        items = self._read()
        changed = False
        for c in items:
            if c.get("id") == card_id:
                # algorithm
                if quality < 3:
                    c["repetitions"] = 0
                    c["interval_days"] = 1
                else:
                    c["repetitions"] = c.get("repetitions", 0) + 1
                    if c["repetitions"] == 1:
                        c["interval_days"] = 1
                    elif c["repetitions"] == 2:
                        c["interval_days"] = 6
                    else:
                        c["interval_days"] = int(c.get("interval_days", 1) * c.get("easiness", 2.5))
                # update easiness
                ef = c.get("easiness", 2.5)
                ef = ef + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
                if ef < 1.3:
                    ef = 1.3
                c["easiness"] = round(ef, 2)
                next_dt = datetime.now(timezone.utc) + timedelta(days=c["interval_days"])
                c["next_review"] = next_dt.isoformat()
                changed = True
                break
        if changed:
            self._write(items)
            return Card(**[c for c in items if c.get("id") == card_id][0])
        return None
