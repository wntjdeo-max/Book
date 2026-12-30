$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
  if (-not (Test-Path 'pc/.venv/Scripts/python.exe')) { py -3.12 -m venv pc/.venv }
  & pc/.venv/Scripts/python.exe -m pip install --requirement pc/requirements.txt
  & pc/.venv/Scripts/python.exe -m pytest tests -q
  if ($LASTEXITCODE -ne 0) { throw 'pytest failed' }
} finally { Pop-Location }
