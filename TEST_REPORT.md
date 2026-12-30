# 검증 결과

실행 환경: Linux x86_64, Python 3.13.5, OpenJDK 21.0.12.1. Windows PowerShell, Gradle, Android SDK/adb는 미설치. 네트워크 DNS 조회가 실패하여 PyPI/Gradle/Google SDK에 접근할 수 없음.

## 실행한 시험

`PYTHONPATH=pc python -m pytest tests -q`

결과: **7 passed in 0.17s**

포함: 테스트 원장 중복 차단, 테스트 전송기 경로, 외부 전송 차단, 인원 축소 허용/거부, 활성 좌석만 선택, 선박 이름 유일 매칭, 엄격한 접수 검증, 날짜별 조합 4건 생성.

## 미실행/미검증

- PySide6 UI 실제 실행, Windows EXE 패키징 및 Windows 외부 환경 실행.
- Android Gradle unit test/lint/assemble, APK 설치 및 기기 실행.
- 전체 사용자 시나리오 3~10회 반복 성능시험, UI 접근성/키보드/회전/백그라운드.
- 선상24/더피싱 공개 일정 및 운영 연동. 운영 사이트에 시험 요청을 보내지 않음.
- DPAPI, Android Keystore/AES-GCM, 알림, 강제종료 복구.

이 결과는 소스 단위시험 통과만 의미하며 앱 완성/운영 예약 성공을 의미하지 않습니다.
