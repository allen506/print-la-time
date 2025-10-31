#!/usr/bin/env python3
"""Print current date and time in Los Angeles, CA (America/Los_Angeles).

Usage:
    python3 print_la_time.py
"""
from datetime import datetime

try:
    # zoneinfo is available in Python 3.9+
    from zoneinfo import ZoneInfo
except Exception:
    raise SystemExit("This script requires Python 3.9+ for the zoneinfo module. Please upgrade Python.")


def get_la_now() -> datetime:
    """Return current datetime in America/Los_Angeles timezone."""
    la_tz = ZoneInfo("America/Los_Angeles")
    return datetime.now(tz=la_tz)


def main() -> None:
    now_la = get_la_now()
    # Example format: 2025-10-30 09:15:00 PDT-0700
    print(now_la.strftime("%Y-%m-%d %H:%M:%S %Z%z"))


if __name__ == "__main__":
    main()
