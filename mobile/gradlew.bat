@echo off
where gradle >nul 2>nul
if errorlevel 1 (echo Gradle 8.11.1 is required. Generate the official wrapper on a connected build machine. 1>&2 & exit /b 127)
gradle %*
