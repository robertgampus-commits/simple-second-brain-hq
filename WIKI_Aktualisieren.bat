@echo off
cd /d "%~dp0"
where python >nul 2>&1
if %errorlevel%==0 (
  python WIKI\_build_wiki.py >nul 2>&1
) else (
  py WIKI\_build_wiki.py >nul 2>&1
)
