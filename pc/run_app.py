from pathlib import Path
import sys, os
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QComboBox, QSpinBox, QDateEdit, QTableWidget, QTableWidgetItem, QMessageBox, QTabWidget, QFormLayout
from PySide6.QtCore import Qt, QDate
from seonsang.store import Store
from seonsang.domain import Job
from seonsang.engine import ReservationEngine, MemoryTransport

class Main(QMainWindow):
 def __init__(self):
  super().__init__(); self.setWindowTitle('선상예약 · 개인용 출조 관리'); self.resize(1120,720)
  root=Path(os.environ.get('LOCALAPPDATA',Path.home()))/'SeonsangReservation'
  self.store=Store(root,test=True); self.transport=MemoryTransport(); self.engine=ReservationEngine(self.store,self.transport)
  self.tabs=QTabWidget(); self.setCentralWidget(self.tabs)
  self.tabs.addTab(self.build_start(),'예약 만들기'); self.tabs.addTab(self.build_people(),'예약자'); self.tabs.addTab(self.build_vessels(),'선박'); self.tabs.addTab(self.build_manage(),'예약 관리')
  self.refresh()
 def build_start(self):
  w=QWidget(); l=QVBoxLayout(w); title=QLabel('안전한 테스트 모드로 시작합니다'); title.setStyleSheet('font-size:22px;font-weight:700;color:#142E3A'); l.addWidget(title)
  form=QFormLayout(); self.vessel=QLineEdit(); self.vessel.setPlaceholderText('예: 야무진2호'); self.angler=QLineEdit(); self.angler.setPlaceholderText('예약자 이름'); self.phone=QLineEdit(); self.phone.setPlaceholderText('휴대전화 (이 화면은 로컬 테스트 전용)'); self.depart=QDateEdit(QDate.currentDate()); self.depart.setCalendarPopup(True); self.people=QSpinBox(); self.people.setRange(1,30); self.people.setValue(2)
  form.addRow('선박명',self.vessel); form.addRow('예약자',self.angler); form.addRow('휴대전화',self.phone); form.addRow('출조일',self.depart); form.addRow('인원',self.people); l.addLayout(form)
  b=QPushButton('테스트 작업 등록'); b.clicked.connect(self.add); l.addWidget(b)
  info=QLabel('선상24·더피싱 운영 연동은 검증되지 않았습니다. 이 버튼은 외부 통신·예약·약관 동의를 수행하지 않습니다.'); info.setWordWrap(True); info.setStyleSheet('color:#536871'); l.addWidget(info); l.addStretch(); return w
 def build_people(self):
  w=QWidget(); l=QVBoxLayout(w); l.addWidget(QLabel('예약자 정보는 현재 PC 로컬 테스트 UI에서만 입력됩니다. 운영 비밀정보 저장·로그인은 비활성입니다.')); self.people_table=QTableWidget(0,2); self.people_table.setHorizontalHeaderLabels(['이름','연락처']); l.addWidget(self.people_table); return w
 def build_vessels(self):
  w=QWidget(); l=QVBoxLayout(w); l.addWidget(QLabel('선박 별칭은 식별에 사용하지 않습니다. UID는 확인된 경우에만 기록하세요.')); self.vessel_table=QTableWidget(0,3); self.vessel_table.setHorizontalHeaderLabels(['실제 선박명','플랫폼','UID']); l.addWidget(self.vessel_table); return w
 def build_manage(self):
  w=QWidget(); l=QVBoxLayout(w); row=QHBoxLayout(); refresh=QPushButton('새로고침'); refresh.clicked.connect(self.refresh); run=QPushButton('선택 작업 테스트 실행'); run.clicked.connect(self.run_selected); row.addWidget(refresh); row.addWidget(run); l.addLayout(row); self.table=QTableWidget(0,6); self.table.setHorizontalHeaderLabels(['상태','출조일','선박','예약자','인원','작업 ID']); self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows); l.addWidget(self.table); return w
 def add(self):
  try:
   name=self.angler.text().strip(); vessel=self.vessel.text().strip()
   if not name or not vessel: raise ValueError('선박명과 예약자 이름을 입력하세요.')
   job=Job.create(platform='manual',vessel_name=vessel,vessel_uid='',departure_date=self.depart.date().toString('yyyy-MM-dd'),angler_id='local-'+name,angler_name=name,people=self.people.value())
   self.store.add_job(job); self.refresh(); QMessageBox.information(self,'등록 완료','테스트 작업을 등록했습니다. 실예약은 전송하지 않습니다.')
  except Exception as e: QMessageBox.warning(self,'확인',str(e))
 def refresh(self):
  if not hasattr(self,'table'): return
  rows=self.store.jobs(); self.table.setRowCount(len(rows))
  for i,r in enumerate(rows):
   vals=[r['status'],r['departure_date'],r['vessel_name'],r['angler_name'],str(r['people']),r['id']]
   for j,v in enumerate(vals): self.table.setItem(i,j,QTableWidgetItem(v))
 def run_selected(self):
  row=self.table.currentRow()
  if row<0: QMessageBox.information(self,'선택','작업을 선택하세요.'); return
  jid=self.table.item(row,5).text()
  try: self.engine.run_test(jid); self.refresh(); QMessageBox.information(self,'테스트 완료','메모리 전송 경로를 확인했습니다. 실제 예약이 아닙니다.')
  except Exception as e: QMessageBox.warning(self,'실행 불가',str(e))

if __name__=='__main__':
 app=QApplication(sys.argv); app.setStyleSheet('QWidget{font-size:14px;color:#142E3A;background:#F3F5F6} QPushButton{background:#006856;color:white;padding:10px;min-height:32px;border-radius:5px} QLineEdit,QDateEdit,QSpinBox,QTableWidget{background:white;padding:6px}'); win=Main(); win.show(); sys.exit(app.exec())
