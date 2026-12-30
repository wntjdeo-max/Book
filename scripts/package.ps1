$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
  & .\pc\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name '선상예약_PC_v1.0' --paths pc pc/run_app.py
  if ($LASTEXITCODE -ne 0) { throw 'PyInstaller failed' }
  New-Item -ItemType Directory -Force output | Out-Null
  Copy-Item 'dist/선상예약_PC_v1.0.exe' output/
  Push-Location mobile
  .\gradlew.bat :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
  if ($LASTEXITCODE -ne 0) { throw 'Android build failed' }
  Copy-Item 'app/build/outputs/apk/debug/app-debug.apk' '../output/선상예약_Android_v1.0_테스트.apk'
  Pop-Location
} finally { Pop-Location }
