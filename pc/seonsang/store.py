from __future__ import annotations
import json, sqlite3, threading
from pathlib import Path
from contextlib import contextmanager

class Store:
    """원장 SQLite. 테스트와 운영 데이터 경로를 분리하며 테스트 전송은 기록만 한다."""
    def __init__(self, root: Path, test: bool = True):
        self.root=Path(root); self.root.mkdir(parents=True, exist_ok=True)
        self.path=self.root / ("test-ledger.sqlite3" if test else "ledger.sqlite3")
        self._lock=threading.RLock()
        with self.connect() as c:
            c.execute("PRAGMA journal_mode=WAL")
            c.execute("PRAGMA synchronous=FULL")
            c.execute("CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, dedupe_key TEXT NOT NULL, status TEXT NOT NULL, payload TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
            c.execute("CREATE INDEX IF NOT EXISTS ix_jobs_dedupe ON jobs(dedupe_key)")
            c.execute("CREATE TABLE IF NOT EXISTS transmissions (job_id TEXT PRIMARY KEY, mode TEXT NOT NULL, recorded_at TEXT DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(job_id) REFERENCES jobs(id))")
    @contextmanager
    def connect(self):
        c=sqlite3.connect(self.path, timeout=10)
        try:
            c.execute("PRAGMA foreign_keys=ON"); yield c; c.commit()
        except: c.rollback(); raise
        finally: c.close()
    def add_job(self, job):
        with self._lock, self.connect() as c:
            if c.execute("SELECT 1 FROM jobs WHERE dedupe_key=?",(job.dedupe_key,)).fetchone(): raise ValueError("같은 선사·선박·날짜·예약자의 중복 작업입니다.")
            c.execute("INSERT INTO jobs(id,dedupe_key,status,payload) VALUES(?,?,?,?)",(job.id,job.dedupe_key,job.status,json.dumps(job.snapshot(),ensure_ascii=False)))
    def jobs(self):
        with self.connect() as c: return [json.loads(r[0]) for r in c.execute("SELECT payload FROM jobs ORDER BY created_at,id")]
    def record_test_transmission(self, job_id):
        with self._lock, self.connect() as c:
            row=c.execute("SELECT payload FROM jobs WHERE id=?",(job_id,)).fetchone()
            if not row: raise KeyError(job_id)
            data=json.loads(row[0])
            if data['mode'] != 'test': raise PermissionError("테스트 경로 외 전송은 차단됩니다.")
            c.execute("INSERT INTO transmissions(job_id,mode) VALUES(?, 'memory-test')",(job_id,))
            data['status']='test_complete'
            c.execute("UPDATE jobs SET status=?,payload=? WHERE id=?",(data['status'],json.dumps(data,ensure_ascii=False),job_id))
    def count_transmissions(self):
        with self.connect() as c: return c.execute("SELECT count(*) FROM transmissions").fetchone()[0]
