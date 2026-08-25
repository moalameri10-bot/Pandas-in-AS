@echo off
setlocal

rem Always run from the directory containing this script.
cd /d "%~dp0"

set "APP_NAME=Pandas-in-AS"
set "ENTRY_POINT=Code\main.py"
set "WORK_DIR=build\pyinstaller"
set "SPEC_DIR=build"
set "DIST_DIR=Code"

echo Building %APP_NAME%.exe ...

set "PYTHON_CMD=py -3"
%PYTHON_CMD% --version >nul 2>&1
if errorlevel 1 (
    set "PYTHON_CMD=python"
    python --version >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Python was not found.
        echo Install Python and add it to PATH.
        exit /b 1
    )
)

%PYTHON_CMD% -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyInstaller is not installed.
    echo Install it with: %PYTHON_CMD% -m pip install pyinstaller
    exit /b 1
)

%PYTHON_CMD% -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --onefile ^
    --console ^
    --name "%APP_NAME%" ^
    --paths "Code" ^
    --workpath "%WORK_DIR%" ^
    --specpath "%SPEC_DIR%" ^
    --distpath "%DIST_DIR%" ^
    "%ENTRY_POINT%"

if errorlevel 1 (
    echo.
    echo ERROR: The EXE build failed.
    exit /b 1
)

echo.
echo Build completed successfully:
echo %CD%\%DIST_DIR%\%APP_NAME%.exe
exit /b 0
