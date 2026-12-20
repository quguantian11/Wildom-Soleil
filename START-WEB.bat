@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Wildom Soleil Web - Local
set "WISDOM_PY="
echo Wildom Soleil Web - Checking Python. Do not type a key yet.
pushd "%~dp0"
if errorlevel 1 goto folder
if not exist "web\app.js" goto incomplete
if not exist "launch_web.py" goto incomplete
chcp 65001 >nul
echo W00 - Start>web-startup.txt
if errorlevel 1 goto incomplete
if exist ".\.venv\Scripts\python.exe" call :probe ".\.venv\Scripts\python.exe"
if defined WISDOM_PY goto found
if exist "..\WISDOM-Start-Fix\.venv\Scripts\python.exe" call :probe "..\WISDOM-Start-Fix\.venv\Scripts\python.exe"
if defined WISDOM_PY goto found
if exist "..\..\WISDOM-Start-Fix\.venv\Scripts\python.exe" call :probe "..\..\WISDOM-Start-Fix\.venv\Scripts\python.exe"
if defined WISDOM_PY goto found
if exist "D:\工作\问光\WISDOM-Start-Fix\.venv\Scripts\python.exe" call :probe "D:\工作\问光\WISDOM-Start-Fix\.venv\Scripts\python.exe"
if defined WISDOM_PY goto found
if exist "D:\工作\问光\WISDOM-Start-Fix\WISDOM-Start-Fix\.venv\Scripts\python.exe" call :probe "D:\工作\问光\WISDOM-Start-Fix\WISDOM-Start-Fix\.venv\Scripts\python.exe"
if defined WISDOM_PY goto found
if exist "%USERPROFILE%\.workbuddy\binaries\python\versions\3.13.12\python.exe" call :probe "%USERPROFILE%\.workbuddy\binaries\python\versions\3.13.12\python.exe"
if defined WISDOM_PY goto found
if exist "%USERPROFILE%\.workbuddy\binaries\python\versions\3.13.14\python.exe" call :probe "%USERPROFILE%\.workbuddy\binaries\python\versions\3.13.14\python.exe"
if defined WISDOM_PY goto found
if exist "%LocalAppData%\Programs\Python\Python313\python.exe" call :probe "%LocalAppData%\Programs\Python\Python313\python.exe"
if defined WISDOM_PY goto found
if exist "%ProgramFiles%\Python313\python.exe" call :probe "%ProgramFiles%\Python313\python.exe"
if defined WISDOM_PY goto found
if exist "%LocalAppData%\Programs\Python\Python312\python.exe" call :probe "%LocalAppData%\Programs\Python\Python312\python.exe"
if defined WISDOM_PY goto found
if exist "%ProgramFiles%\Python312\python.exe" call :probe "%ProgramFiles%\Python312\python.exe"
if defined WISDOM_PY goto found
if exist "%LocalAppData%\Programs\Python\Python311\python.exe" call :probe "%LocalAppData%\Programs\Python\Python311\python.exe"
if defined WISDOM_PY goto found
if exist "%ProgramFiles%\Python311\python.exe" call :probe "%ProgramFiles%\Python311\python.exe"
if defined WISDOM_PY goto found
py -3.13 -I -c "import sys" >nul 2>&1
if not errorlevel 1 goto py313
py -3.12 -I -c "import sys" >nul 2>&1
if not errorlevel 1 goto py312
py -3.11 -I -c "import sys" >nul 2>&1
if not errorlevel 1 goto py311
python -I -c "import sys" >nul 2>&1
if errorlevel 1 goto missing
python -I -X utf8 launch_web.py
goto finished
:py313
py -3.13 -I -X utf8 launch_web.py
goto finished
:py312
py -3.12 -I -X utf8 launch_web.py
goto finished
:py311
py -3.11 -I -X utf8 launch_web.py
goto finished
:probe
"%~1" -I -c "import sys; assert (3,11) <= sys.version_info[:2] <= (3,13)" >nul 2>&1
if not errorlevel 1 set "WISDOM_PY=%~1"
exit /b
:found
"%WISDOM_PY%" -I -X utf8 launch_web.py
:finished
if errorlevel 1 echo W06 - stopped >>web-startup.txt
goto end
:missing
echo W07 - Python not found >>web-startup.txt
echo W07 - 请把解压后的 Wildom Soleil 文件夹放在原来成功的 WISDOM-Start-Fix 文件夹旁边。
goto end
:incomplete
echo W08 - Extract ALL files into a writable folder.
:end
popd
goto hold
:folder
echo W09 - Folder unavailable.
:hold
echo Stopped. Do not enter your key.
pause
endlocal
