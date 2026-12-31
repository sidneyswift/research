"""Offline model of a lost reply, a delayed retry and an expiring receipt."""

import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple


class Policy(NamedTuple):
    retry_at: int
    keep_for: int


def submit(path, key, now, keep_for):
    # A new connection for every request. One sequential sender, logical seconds.
    db = sqlite3.connect(path)
    try:
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS jobs (request_key TEXT)")
            db.execute("CREATE TABLE IF NOT EXISTS receipts (request_key TEXT PRIMARY KEY, expires INTEGER)")
            db.execute("DELETE FROM receipts WHERE expires <= ?", (now,))
            inserted = db.execute("INSERT OR IGNORE INTO receipts VALUES (?, ?)", (key, now + keep_for))
            if inserted.rowcount:
                db.execute("INSERT INTO jobs VALUES (?)", (key,))
        return "accepted"
    finally:
        db.close()


def replay(policy):
    with TemporaryDirectory() as folder:
        path = Path(folder) / "spool.db"
        # The first transaction commits. Its reply never reaches the client.
        submit(path, "poster", 0, policy.keep_for)
        reply = submit(path, "poster", policy.retry_at, policy.keep_for)
        db = sqlite3.connect(path)
        try:
            count = db.execute("SELECT count(*) FROM jobs WHERE request_key = 'poster'").fetchone()[0]
        finally:
            db.close()
        return reply, count


def main():
    cases = [
        ("base", Policy(5, 60), 1),
        ("A only", Policy(30, 60), 1),
        ("B only", Policy(5, 20), 1),
        ("A + B", Policy(30, 20), 2),
        ("at expiry", Policy(30, 30), 2),
        ("repaired", Policy(30, 31), 1),
    ]
    for name, policy, expected in cases:
        reply, jobs = replay(policy)
        print(f"{name:10}  reply={reply}  jobs={jobs}  {'pass' if jobs == 1 else 'reject'}")
        if (reply, jobs) != ("accepted", expected):
            raise SystemExit(f"Unexpected replay result for {name}")


if __name__ == "__main__":
    main()
