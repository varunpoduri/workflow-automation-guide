"""A small workflow that survives duplicates, timeouts and crashes.

Standard library only. Run `python reliable_workflow.py` for the demo and tests.

A "new client" event creates a CRM record, a project and an invoice profile.
The fake services below fail in the ways real ones do. Replace them with your
own API calls and pass the idempotency key on, if the service supports one.
"""
import json
import random
import sqlite3
import time

LEASE_SECONDS = 300


class Temporary(Exception):
    """Timeout, 429 or 5xx. Trying again may work."""


class Permanent(Exception):
    """Bad data or no permission. Trying again will not help."""


def open_store(path=":memory:"):
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS runs (
            run_key TEXT PRIMARY KEY, status TEXT NOT NULL,
            lease_until REAL NOT NULL, note TEXT NOT NULL DEFAULT '');
        CREATE TABLE IF NOT EXISTS steps (
            run_key TEXT, step TEXT, result TEXT NOT NULL,
            PRIMARY KEY (run_key, step));
    """)
    return db


def claim(db, run_key, now):
    """True if this worker may process the run.

    One statement decides, so two copies arriving together cannot both win.
    A crashed worker's claim expires, and a finished run is never claimed again.
    """
    with db:
        cur = db.execute(
            "INSERT INTO runs (run_key, status, lease_until) VALUES (?, 'running', ?) "
            "ON CONFLICT (run_key) DO UPDATE SET status = 'running', lease_until = excluded.lease_until "
            "WHERE runs.status != 'done' AND runs.lease_until <= ?",
            (run_key, now + LEASE_SECONDS, now),
        )
    return cur.rowcount == 1


def finish(db, run_key, status, note=""):
    with db:
        db.execute("UPDATE runs SET status = ?, note = ?, lease_until = 0 WHERE run_key = ?",
                   (status, note, run_key))


def with_retry(call, tries=4, base=0.5, cap=8.0, sleep=time.sleep, rng=random):
    """Retry temporary faults only, waiting a random time up to a growing limit."""
    for attempt in range(1, tries + 1):
        try:
            return call()
        except Temporary:
            if attempt == tries:
                raise
            sleep(rng.uniform(0, min(cap, base * 2 ** (attempt - 1))))


def do_step(db, run_key, step, action, **retry):
    """Run a step once. If it already finished, return the saved result."""
    row = db.execute("SELECT result FROM steps WHERE run_key = ? AND step = ?", (run_key, step)).fetchone()
    if row:
        return json.loads(row[0])
    result = with_retry(lambda: action(f"{run_key}:{step}"), **retry)
    with db:
        db.execute("INSERT INTO steps VALUES (?, ?, ?)", (run_key, step, json.dumps(result)))
    return result


def new_client(db, event, crm, projects, invoices, now=None, **retry):
    """Returns 'done', 'skipped' (duplicate), 'retry_later' or 'needs_review'."""
    run_key = f"new_client:{event['id']}"
    if not claim(db, run_key, time.time() if now is None else now):
        return "skipped"
    try:
        contact = do_step(db, run_key, "crm", lambda k: crm.create(k, name=event["name"]), **retry)
        do_step(db, run_key, "project", lambda k: projects.create(k, contact=contact), **retry)
        do_step(db, run_key, "invoice", lambda k: invoices.create(k, contact=contact), **retry)
    except Temporary as err:
        finish(db, run_key, "retry_later", str(err))
        return "retry_later"
    except Permanent as err:
        finish(db, run_key, "needs_review", str(err))
        return "needs_review"
    finish(db, run_key, "done")
    return "done"


class FakeService:
    """Remembers idempotency keys, and misbehaves according to a script."""

    def __init__(self, name, script=()):
        self.name, self.script, self.records, self.calls = name, list(script), {}, 0

    def create(self, key, **fields):
        self.calls += 1
        fault = self.script.pop(0) if self.script else "ok"
        if fault == "down":
            raise Temporary(f"{self.name}: 503")
        if fault == "bad":
            raise Permanent(f"{self.name}: 400 invalid data")
        if fault == "crash":
            raise KeyboardInterrupt  # stands in for the process being killed
        record = self.records.setdefault(key, f"{self.name}-{len(self.records) + 1}")
        if fault == "lost_reply":  # the work was done, but we never heard back
            raise Temporary(f"{self.name}: timeout")
        return record


def test():
    quick = {"sleep": lambda s: None}
    event = {"id": "evt_1", "name": "Example Ltd"}

    def services(crm=(), projects=(), invoices=()):
        return FakeService("crm", crm), FakeService("project", projects), FakeService("invoice", invoices)

    def counts(group):
        return [len(s.records) for s in group]

    db, s = open_store(), services(crm=["down", "down"])
    assert new_client(db, event, *s, **quick) == "done" and s[0].calls == 3
    print("Two 503s, then success:        ", counts(s))

    assert new_client(db, event, *s, **quick) == "skipped" and counts(s) == [1, 1, 1]
    print("Same event delivered again:    ", counts(s))

    db, s = open_store(), services(projects=["lost_reply"])
    assert new_client(db, event, *s, **quick) == "done" and counts(s) == [1, 1, 1]
    print("Reply lost after the work:     ", counts(s))

    db, s = open_store(), services(invoices=["bad"])
    assert new_client(db, event, *s, **quick) == "needs_review" and s[2].calls == 1
    assert new_client(db, event, *s, **quick) == "done" and counts(s) == [1, 1, 1]
    assert s[0].calls == 1, "finished steps are not repeated"
    print("Bad data, fixed, then re-run:  ", counts(s))

    db, s = open_store(), services(projects=["down"] * 4)
    assert new_client(db, event, *s, **quick) == "retry_later" and s[1].calls == 4
    print("Service down, gave up politely:", counts(s))

    db, s = open_store(), services(projects=["crash"])
    try:
        new_client(db, event, *s, now=1000, **quick)
    except KeyboardInterrupt:
        pass
    assert new_client(db, event, *s, now=1010, **quick) == "skipped", "claim still held"
    assert new_client(db, event, *s, now=1000 + LEASE_SECONDS, **quick) == "done"
    assert counts(s) == [1, 1, 1]
    print("Killed half way, then resumed: ", counts(s))
    print("All workflow tests passed. Counts are [CRM, project, invoice] records.")


if __name__ == "__main__":
    test()
