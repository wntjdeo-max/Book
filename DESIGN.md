# 설계

- `shared/`: 문자열 버전, 데이터/상태 스키마, 디자인 토큰, 합성 시험 fixture.
- `pc/seonsang/domain.py`: 불변 작업·중복 키·KST·선박 식별·날짜별 작업 생성.
- `pc/seonsang/store.py`: 테스트/운영 경로가 다른 SQLite 원장, 디스크 커밋.
- `pc/seonsang/engine.py`: 주입형 메모리 전송, 외부 차단, 인원/좌석/접수 검증.
- `pc/run_app.py`: PySide6 기본 탭 UI.
- `mobile/`: Java 17 / AGP 8.10.1 / Gradle 8.11.1 / API 28-35 기반 WebView 로컬 UI.

현재는 안전한 테스트 전용 스캐폴드다. 완전한 예약 마법사, Android Keystore 저장, PC DPAPI, 알림/백그라운드, 실제 어댑터, 외부 통신은 포함하지 않는다.
