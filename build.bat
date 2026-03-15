@echo off
echo ===============================================
echo  progore843 executor EXE Builder (chud edition)
echo ===============================================
echo.

echo Checking Python...
python --version
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    pause
    exit
)

echo.
echo Installing PyInstaller...
pip install --upgrade pyinstaller

echo.
echo Removing old builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist progore843_executor.spec del progore843_executor.spec

echo.
echo Building executable...
python -m PyInstaller --onefile progore843_executor.py

echo.
echo ===============================
echo Build process finished.
echo ===============================

if exist dist (
    echo SUCCESS: EXE is in the dist folder.
) else (
    echo ERROR: dist folder not created. Build likely failed above.
)

pause