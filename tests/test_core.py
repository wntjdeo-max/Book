import sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'pc'))
from seonsang.domain import Job, make_jobs_by_date, match_vessel
from seonsang.store import Store
from seonsang.engine import *

def job(**kw):
 d=dict(platform='manual',vessel_name='야무진2호',vessel_uid='U1',departure_date='2027-09-01',angler_id='A1',angler_name='홍길동',people=2)
 d.update(kw); return Job.create(**d)
def test_job_dedupe_and_ledger(tmp_path):
 s=Store(tmp_path); j=job(); s.add_job(j)
 try: s.add_job(job(people=1)); assert False
 except ValueError: pass
 t=MemoryTransport(); ReservationEngine(s,t).run_test(j.id)
 assert s.count_transmissions()==1 and s.jobs()[0]['status']=='test_complete'
def test_transport_blocked():
 try: ExternalBlockedTransport().send({'x':1}); assert False
 except PermissionError: pass
def test_people_rules():
 assert choose_people(2,1,True)==1
 assert choose_people(2,1,False) is None
 assert choose_people(2,None,True) is None
 assert choose_people(2,3,False)==2
def test_active_seats_only():
 active=[7,8,22,23,24]
 assert allocate_seats(active,[7,8,22,23,24],5,True,False)==[7,8,22,23,24]
 assert allocate_seats(active,[1,2],2,True,False) is None
 assert allocate_seats(active,[1],2,False,True)==[7,8]
def test_vessel_matching():
 c=[{'realName':'☆발키리호☆','uid':'x'},{'realName':'시크릿1호','uid':'1'},{'realName':'시크릿2호','uid':'2'}]
 assert match_vessel('발키리호',c)==c[0]
 assert match_vessel('시크릿2호',c)==c[2]
 assert match_vessel('시크릿',c) is None
def test_receipt_strict():
 expected={'vessel':'야무진2호','date':'2027-09-01','angler':'홍길동','people':2}
 good={'status_text':'예약 완료','reservation_number':'R-123',**expected}
 assert verify_receipt(good,expected)
 for change in [{'reservation_number':'0'},{'date':'2027-09-02'},{'people':1},{'status_text':'접수 처리 중'}]:
  assert not verify_receipt({**good,**change},expected)
def test_date_matrix():
 rows=[{'platform':'x','vessel_name':'A호','date':'2027-09-04','anglers':[{'id':'h','name':'홍길동','people':4},{'id':'k','name':'김가람','people':2}]},{'platform':'x','vessel_name':'A호','date':'2027-09-18','anglers':[{'id':'h','name':'홍길동','people':2},{'id':'i','name':'이바다','people':6}]}]
 assert len(make_jobs_by_date(rows))==4
