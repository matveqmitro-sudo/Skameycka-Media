@echo off
setlocal
cd /d "%~dp0"
if not exist "yt-dlp.exe" exit /b 2
if not exist "ffmpeg.exe" exit /b 2
if not exist "app.ico" python main.py --make-icon
if not exist "app.ico" exit /b 2
set "MB_STAGE=%TEMP%\SkameyckaMedia-build"
if not exist "%MB_STAGE%" mkdir "%MB_STAGE%"
python -m PyInstaller --noconfirm --onefile --windowed --name SkameyckaMedia --icon "%~dp0app.ico" --add-data "%~dp0app.ico;." --collect-data tkinterdnd2 --collect-all customtkinter --collect-all pdf2docx --collect-data reportlab --hidden-import win32com.client --hidden-import pythoncom --add-binary "%~dp0yt-dlp.exe;." --add-binary "%~dp0ffmpeg.exe;." --distpath "%MB_STAGE%\dist" --workpath "%MB_STAGE%\work" --specpath "%MB_STAGE%" main.py
if errorlevel 1 exit /b 1
copy /y "%MB_STAGE%\dist\SkameyckaMedia.exe" "%~dp0SkameyckaMedia.exe" >nul
if errorlevel 1 (
  echo Built executable: "%MB_STAGE%\dist\SkameyckaMedia.exe"
  echo Run build.bat as administrator to copy it to the project folder.
  exit /b 1
)
echo Built "%~dp0SkameyckaMedia.exe"
