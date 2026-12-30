from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol

class Clock(Protocol):
    def now(self): ...
class Transport(Protocol):
    def send(self, payload): ...

class ExternalBlockedTransport:
    def send(self, payload): raise PermissionError("외부 네트워크 전송은 안전 차단기에 의해 거부되었습니다.")

class MemoryTransport:
    """메모리 전용. 외부 요청 객체나 네트워크 기능이 존재하지 않는다."""
    def __init__(self): self.sent=[]
    def send(self, payload): self.sent.append(dict(payload)); return {"kind":"simulated","accepted":False}

@dataclass(frozen=True)
class Availability:
    state: str
    remaining: int | None = None
    checked_at: str | None = None
    source: str = "synthetic"

    def label(self):
        return {"not_checked":"조회 전","loading":"조회 중","none":"결과 없음","unpublished":"아직 미공개","no_button":"버튼 없음","sold_out":"매진","network_error":"통신 장애","stale":"이전 조회값","unknown":"미확인","available":"공개 잔여석"}.get(self.state,"미확인")

def choose_people(requested: int, remaining: int | None, allow_reduce: bool) -> int | None:
    if remaining is None or remaining < 0: return None
    if remaining >= requested: return requested
    if allow_reduce and remaining > 0: return remaining
    return None

def allocate_seats(active_seats: list[int], requested: list[int], count: int, preferred_only: bool, allow_other: bool) -> list[int] | None:
    if count < 1: return None
    active=set(active_seats)
    chosen=[]
    for n in requested:
        if n in active and n not in chosen: chosen.append(n)
    if preferred_only and len(chosen) < count: return None
    if allow_other:
        chosen.extend(n for n in sorted(active) if n not in chosen)
    result=chosen[:count]
    return result if len(result)==count else None

def verify_receipt(response: dict, expected: dict) -> bool:
    """동일 접수 단위의 단일 예약번호와 완료 문구, 모든 핵심 필드가 일치해야 한다."""
    if not isinstance(response,dict): return False
    if response.get('status_text') != '예약 완료': return False
    number=response.get('reservation_number')
    if not isinstance(number,str) or not number.strip() or number.strip().lower() in {'null','false','0'}: return False
    return all(response.get(k)==expected.get(k) for k in ('vessel','date','angler','people'))

class ReservationEngine:
    def __init__(self, store, transport, mode="test"):
        if mode != "test": raise PermissionError("실예약 실행은 비활성화되어 있습니다.")
        if not isinstance(transport, MemoryTransport): raise PermissionError("테스트 모드에는 메모리 전송기만 허용됩니다.")
        self.store=store; self.transport=transport
    def run_test(self, job_id):
        jobs={j['id']:j for j in self.store.jobs()}
        job=jobs[job_id]
        self.transport.send({"job_id":job_id,"vessel":job['vessel_name'],"date":job['departure_date'],"people":job['people']})
        self.store.record_test_transmission(job_id)
