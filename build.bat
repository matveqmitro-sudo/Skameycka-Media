@echo off
setlocal
cd /d "%~dp0"
if not exist "yt-dlp.exe" exit /b 2
if not exist "ffmpeg.exe" exit /b 2
if not exist "app.ico" python main.py --make-icon
if not exist "app.ico" exit /b 2
set "MB_STAGE=%TEMP%\SkameyckaMedia-build"
if not exist "%MB_STAGE%" mkdir "%MB_STAGE%"
python -m PyInstaller --noconfirm --onefile --windowed --name SkameyckaMedia --icon "%~dp0app.ico" --add-data "%~dp0app.ico;." --add-data "%~dp0LICENSE;." --add-data "%~dp0RELEASE_INSTRUCTIONS.txt;." --add-data "%~dp0THIRD_PARTY_NOTICES.txt;." --collect-data tkinterdnd2 --collect-all customtkinter --collect-all pdf2docx --collect-data reportlab --hidden-import win32com.client --hidden-import pythoncom --add-binary "%~dp0yt-dlp.exe;." --add-binary "%~dp0ffmpeg.exe;." --distpath "%~dp0dist" --workpath "%MB_STAGE%\work" --specpath "%MB_STAGE%" main.py
if errorlevel 1 exit /b 1
python -c "from pathlib import Path; from zipfile import ZIP_DEFLATED, ZipFile; d=Path('dist'); source=d/'SkameyckaMedia.exe'; z=ZipFile(d/'SkameyckaMedia_v1.1_Windows.zip', 'w', compression=ZIP_DEFLATED, compresslevel=1); z.write(source, source.name); doc=Path('RELEASE_INSTRUCTIONS.txt'); z.write(Path('LICENSE'), 'LICENSE.txt'); z.write(Path('THIRD_PARTY_NOTICES.txt'), 'THIRD_PARTY_NOTICES.txt'); z.write(doc, '\u0418\u041d\u0421\u0422\u0420\u0423\u041a\u0426\u0418\u042f.txt') if doc.is_file() else None; z.close()"
if errorlevel 1 exit /b 1
echo Built "%~dp0dist\SkameyckaMedia.exe"
echo Packaged "%~dp0dist\SkameyckaMedia_v1.1_Windows.zip"
