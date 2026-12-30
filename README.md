# 선상예약 1.0

개인용 출조 예약 관리의 **오프라인 테스트용 초기 구현**입니다. 기본 모드는 테스트이며 선상24·더피싱 실운영 연결, 인증, 신청 전송, 결제, 취소는 구현/검증되지 않았습니다. 테스트 실행은 로컬 메모리 전송기와 테스트 SQLite 원장만 사용합니다.

## 처음 실행
1. Windows에서 Python 3.12 x64와 JDK 21, Android SDK API 35를 준비합니다.
2. PowerShell에서 프로젝트 폴더로 이동해 `./scripts/verify.ps1`을 실행합니다.
3. `./scripts/package.ps1`로 PC EXE와 Android 테스트 APK를 빌드합니다. Android 빌드에는 Gradle 8.11.1과 Android SDK가 필요합니다.

PC 앱: `pc/run_app.py` (PySide6 설치 필요). 테스트 데이터는 Windows `%LOCALAPPDATA%/SeonsangReservation/test-ledger.sqlite3`에 저장됩니다. 테스트 원장은 실사용 원장과 분리됩니다.

## 안전 제한
- 실예약 전송은 코드에서 거부됩니다.
- 선사 어댑터는 운영 연결이 검증되지 않아 제공되지 않습니다.
- 이름·전화번호 등 실제 개인정보를 테스트 앱에 입력하지 마세요.
- 로컬 중복 방지 원장은 다른 기기와 공유되지 않습니다.
