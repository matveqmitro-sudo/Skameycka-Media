[Русский](README.md) | [English](README_EN.md)

# Skameycka Media

A free Windows desktop app for downloading media from links, fitting files under attachment limits, and converting documents, images, video, and audio. No ads, subscriptions, or app-imposed quotas. File processing and storage stay on your PC. Downloads, previews, and yt-dlp updates require internet access.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)

![Skameycka Media switching between its three tabs](assets/demo.gif)

## Features

- **Link downloader.** Paste a URL to preview the thumbnail, title, duration, and platform when available. yt-dlp supports sources including YouTube, TikTok, VK, SoundCloud, and many others. Choose the best available MP4 (up to 4K where the source offers it), a 1080p or 720p cap, or 320 kbps MP3. Downloads can be watermark-free when the source provides a clean stream. The app does not remove a watermark embedded in a video. Availability, quality, and sign-in requirements depend on the platform. [yt-dlp supported sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).
- **Smart compression.** Pick the 10 MB, 25 MB, or 50 MB presets for Discord-style attachments, email, or Telegram. Set a custom target in MB (for example `0.25` for 250 KB) or as a percentage of the original file. Works with video, audio, JPG, PNG, WEBP, and PDF. The app checks the output and reports targets it cannot reach. Check the recipient service's current attachment limit before sending.
- **Document conversion.** Export DOCX to PDF through Microsoft Word when available, or use the offline fallback with Cyrillic support and simplified layout. Convert PDF to DOCX, TXT or Markdown to PDF, extract text, merge PDFs, and extract selected pages. Scanned PDFs require OCR before text extraction.
- **Image and media conversion.** Drag files in from Explorer. Convert images to PNG, JPG, WEBP, BMP, and ICO or combine photos into a PDF. Supported media output includes MP4, MKV, WEBM, AVI, MOV, GIF, MP3, WAV, OGG, and FLAC. Trim by start and end times in `mm:ss`. Stream-copy trimming requires matching input and output formats and follows keyframes.
- **One-click yt-dlp updates.** Update the user-local engine from the sidebar. Long-running tasks run in the background with progress and a cancel button.

## Screenshots

| Link downloader | Smart compression | Universal converter |
| --- | --- | --- |
| [![Downloader](assets/tab_downloader.png)](assets/tab_downloader.png) | [![Compressor](assets/tab_compressor.png)](assets/tab_compressor.png) | [![Converter](assets/tab_converter.png)](assets/tab_converter.png) |

## Installation

### Portable Windows executable

Open [Releases](https://github.com/matveqmitro-sudo/Skameycka-Media/releases). If `SkameyckaMedia.exe` is available, download and run it. The standalone build includes Python, the GUI, FFmpeg, and yt-dlp. If a binary has not been published yet, run from source.

### Run from source

Use Windows x64, Python 3.13, and Git. Download `yt-dlp.exe` from the [official yt-dlp releases](https://github.com/yt-dlp/yt-dlp/releases) and `ffmpeg.exe` from a [Windows FFmpeg Essentials build](https://www.gyan.dev/ffmpeg/builds/#release-builds). Place both executables next to `main.py`.

```powershell
git clone https://github.com/matveqmitro-sudo/Skameycka-Media.git
cd Skameycka-Media
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The default output location is `Videos\Skameycka Media` in your home directory. Change it in the sidebar. To build the standalone executable, run `build.bat` with the dependencies installed and Python available on `PATH`, for example from the activated virtual environment.

The project is licensed under [AGPL-3.0](LICENSE). Third-party licensing and source links are listed in the [release instructions](RELEASE_INSTRUCTIONS.txt).

## 💖 Support the Author

If the app helped, star the repository or pick a way to support its development.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)
