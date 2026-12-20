"""Single-host rolling reservations. All workers share one durable database."""
import sqlite3
from contextlib import closing
from time import time, monotonic, sleep
from threading import Lock
import logging

_writer = Lock()
_WAIT = 5.0
_log = logging.getLogger(__name__)


def _begin(db, deadline):
    # Retry only before any changes. Never retry a commit of uncertain status.
    while True:
        try:
            db.execute("BEGIN IMMEDIATE")
            return
        except sqlite3.OperationalError as exc:
            if (getattr(exc, "sqlite_errorcode", 0) & 255) not in (5, 6):
                raise
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise
            sleep(min(.025, remaining))


def reserve(path, subject, cap, upper, now=None):
    """Cost in integer microcurrency units. No refunds on timeout."""
    if not subject or any(type(v) is not int or v<=0 for v in (cap,upper)):
        return 'disabled'
    deadline = monotonic() + _WAIT
    if not _writer.acquire(timeout=_WAIT):
        _log.warning("ledger unavailable: writer queue timeout")
        return 'disabled'
    stage = "open"
    try:
        with closing(sqlite3.connect(path, timeout=.1)) as db, db:
            stage = "begin"
            _begin(db, deadline)
            stage = "transaction"
            now = int(time()) if now is None else now
            db.execute("CREATE TABLE IF NOT EXISTS holds(t INTEGER, subject TEXT, amount INTEGER)")
            db.execute("DELETE FROM holds WHERE t < ?",(now-86400,))
            n,amount,own,rpm=db.execute(
                "SELECT count(*),coalesce(sum(amount),0),count(*) FILTER(WHERE subject=?),"
                "count(*) FILTER(WHERE subject=? AND t>?) FROM holds",
                (subject,subject,now-60)).fetchone()
            if amount+upper>cap or n>=30:
                return 'global'
            if own>=10 or rpm>=3:
                return 'limited'
            db.execute("INSERT INTO holds VALUES(?,?,?)",(now,subject,upper))
            return 'allow'
    except (sqlite3.Error, OverflowError) as exc:
        _log.warning("ledger unavailable: %s %s", stage,
                     getattr(exc, "sqlite_errorname", type(exc).__name__))
        return 'disabled'
    finally:
        _writer.release()

def reserve_test_call():
    """One internal tester pool. No identity supplied by the browser."""
    import os
    from pathlib import Path
    try:
        if os.getenv("WISDOM_TEST_AUTHORIZED") != "1":
            return "disabled"
        path = Path(os.environ["WISDOM_LEDGER"])
        if not path.is_absolute() or not path.is_file() or path.is_symlink():
            return "disabled"
        cap, upper = (int(os.environ[k]) for k in
                      ("WISDOM_CAP_MICRO", "WISDOM_MAX_CALL_MICRO"))
        if max(cap, upper) > 2**63 - 1:
            return "disabled"
        return reserve(path, "internal", cap, upper)
    except (KeyError, ValueError, OSError):
        return "disabled"
