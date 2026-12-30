# 작업 목록

1. [x] 빈 작업 위치와 실행 환경 확인
2. [x] 공유 스키마/버전/상태 작성
3. [x] Python 도메인·SQLite 원장·테스트 전송 차단 작성
4. [x] 기본 PC PySide6 UI 소스 작성
5. [x] Android Java/WebView 기본 프로젝트 작성
6. [x] 핵심 안전 규칙 단위시험 작성
7. [ ] 의존성 설치 및 Windows/Android 빌드 (DNS/플랫폼 도구 부재로 차단)
8. [ ] 전체 요구 시나리오 확장 및 실제 UI/기기 QA
9. [x] 산출물·해시 생성 및 재검증

## 실패 시도 및 다음 시작점
- PyPI, Gradle 배포 서버, Google Android SDK 저장소 접근: DNS `Temporary failure in name resolution`으로 실패.
- 현재 컨테이너는 Linux이며 `pwsh`, Gradle, adb, sdkmanager 없음. Python 3.13.5, JDK 21만 확인.
- 다음 시작점: 인터넷 가능한 Windows x64 PC에서 Python 3.12, PowerShell, JDK 21, Android SDK API 35를 준비하고 `scripts/verify.ps1`, 이후 `scripts/package.ps1` 실행. Gradle Wrapper 공식 JAR를 생성/추가한 뒤 모바일 빌드.
