"""Simple CLI for Smart Academic Assistant."""
import argparse
import json
from pathlib import Path

from .gpa import calculate_gpa
from .planner import Planner
from .flashcards import FlashcardStore


def cli(argv=None):
    p = argparse.ArgumentParser(prog="smart_academic_assistant")
    sub = p.add_subparsers(dest="cmd")

    gpa = sub.add_parser("gpa")
    gpa.add_argument("--courses", required=True, help="JSON list of {grade,credits}")

    plan = sub.add_parser("plan-add")
    plan.add_argument("title", help="Event title")
    plan.add_argument("--start", help="ISO datetime string", required=True)
    plan.add_argument("--end", help="ISO datetime string")
    plan.add_argument("--notes", help="Notes")

    fc_add = sub.add_parser("flash-add")
    fc_add.add_argument("front")
    fc_add.add_argument("back")

    fc_due = sub.add_parser("flash-due")

    args = p.parse_args(argv)
    if args.cmd == "gpa":
        courses = json.loads(args.courses)
        print(calculate_gpa(courses))

    elif args.cmd == "plan-add":
        pl = Planner()
        from datetime import datetime

        start = datetime.fromisoformat(args.start)
        end = datetime.fromisoformat(args.end) if args.end else None
        ev = pl.add_event(args.title, start, end, args.notes)
        print("Added:", ev)

    elif args.cmd == "flash-add":
        fs = FlashcardStore()
        card = fs.add_card(args.front, args.back)
        print("Added card:", card)

    elif args.cmd == "flash-due":
        fs = FlashcardStore()
        for c in fs.list_due():
            print(c)

    else:
        p.print_help()


if __name__ == "__main__":
    cli()
