# 프로젝트 상태

- 이름: 선상예약
- 버전: 1.0 (shared/version.json 단일 기준)
- Android applicationId: kr.co.seonsang.reservation / versionCode 1
- 현재 상태: 독립 구현한 테스트 전용 초기 소스. 운영 예약 기능/선사 연동 없음.
- 작업 위치: `/mnt/data/선상예약`
- 검증: Python pytest 7개 통과. `python -m compileall -q pc tests` 통과.
- 빌드 장애: 실행 컨테이너가 Linux. Windows PowerShell/Win32 패키징 불가. Gradle/Android SDK 미설치. 외부 DNS 차단으로 의존성 및 Gradle 배포물 다운로드 불가.
- Android wrapper: `gradle-wrapper.properties`와 launcher 스크립트는 있으나 공식 `gradle-wrapper.jar`는 네트워크 차단으로 포함하지 못함. 연결된 환경에서 공식 wrapper를 생성해야 함.
- 다음 시작: Windows x64에서 Python 3.12 및 JDK 21, Android SDK API 35 설치 → `scripts/verify.ps1` → 공식 Gradle wrapper 생성 → `scripts/package.ps1`.
