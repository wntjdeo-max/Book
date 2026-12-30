from __future__ import annotations
import re, unicodedata, uuid, hashlib
from dataclasses import dataclass, asdict
from datetime import date, datetime
from zoneinfo import ZoneInfo

KST = ZoneInfo("Asia/Seoul")
STATUSES = {"draft":"초안", "registered":"등록", "waiting":"대기", "preparing":"준비 중", "ready":"준비 완료", "preflight":"전송 전 점검", "transmission_recorded":"전송 기록", "receipt_confirmed":"접수 확인", "test_complete":"테스트 완료", "unpublished":"미공개", "sold_out":"매진", "needs_input":"필수 선택", "rejected":"명확한 거절", "unknown_receipt":"접수 여부 확인 필요", "stopped":"중지", "expired":"만료", "completed":"접수 완료", "unknown":"미확인"}

def vessel_key(value: str) -> str:
    s = unicodedata.normalize("NFKC", value or "").casefold()
    s = re.sub(r"[☆★\s_*＿\-–—·ㆍ]+", "", s)
    s = re.sub(r"호$", "", s)
    return s

def match_vessel(query: str, candidates: list[dict]) -> dict | None:
    """공식 UID/정확명 우선. 정규화 별칭은 유일할 때만 매칭."""
    q = unicodedata.normalize("NFKC", query or "").strip().casefold()
    exact = [v for v in candidates if q and (str(v.get('uid','')).casefold() == q or str(v.get('realName','')).strip().casefold() == q)]
    if len(exact) == 1: return exact[0]
    if len(exact) > 1: raise ValueError("선박 식별자가 중복됩니다. 직접 확인해 주세요.")
    k = vessel_key(query)
    hits = [v for v in candidates if k and vessel_key(v.get('realName','')) == k]
    if len(hits) == 1: return hits[0]
    if len(hits) > 1: raise ValueError("선박 후보가 여러 개입니다. 직접 확인해 주세요.")
    return None

@dataclass(frozen=True)
class Job:
    id: str
    dedupe_key: str
    mode: str
    platform: str
    vessel_name: str
    vessel_uid: str
    departure_date: str
    angler_id: str
    angler_name: str
    people: int
    allow_reduce: bool
    open_at: str
    deadline: str
    status: str = "registered"

    @classmethod
    def create(cls, *, platform, vessel_name, vessel_uid, departure_date, angler_id, angler_name, people, allow_reduce=False, open_at="", deadline="", mode="test"):
        date.fromisoformat(departure_date)
        if int(people) < 1: raise ValueError("인원은 1명 이상이어야 합니다.")
        if mode not in ("test", "live_review"): raise ValueError("지원하지 않는 실행 모드입니다.")
        if mode != "test": raise ValueError("실예약 전송은 이 빌드에서 비활성입니다. 확인 단계만 지원합니다.")
        dedupe = hashlib.sha256(f"{platform}|{vessel_uid}|{departure_date}|{angler_id}".encode()).hexdigest()
        return cls(str(uuid.uuid4()), dedupe, mode, platform, vessel_name, vessel_uid, departure_date, angler_id, angler_name, int(people), bool(allow_reduce), open_at, deadline)

    def snapshot(self): return asdict(self)

def make_jobs_by_date(rows: list[dict]) -> list[Job]:
    jobs=[]
    for row in rows:
        for person in row.get("anglers", []):
            jobs.append(Job.create(platform=row["platform"], vessel_name=row["vessel_name"], vessel_uid=row.get("vessel_uid", ""), departure_date=row["date"], angler_id=person["id"], angler_name=person["name"], people=person["people"], allow_reduce=row.get("allow_reduce", False), open_at=row.get("open_at", ""), deadline=row.get("deadline", "")))
    return sorted(jobs, key=lambda j: (j.open_at, j.departure_date, j.vessel_name, j.angler_name))

def kst_datetime(value: str) -> datetime:
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None: raise ValueError("시간대가 포함된 ISO-8601 시각이 필요합니다.")
    return dt.astimezone(KST)
