[English](README.md) | [Русский](README_RU.md)

[![Download EXE (Releases)](https://img.shields.io/badge/Download_EXE-Releases-2563EB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/matveqmitro-sudo/Skameycka-Media/releases/download/v1.0/SkameyckaMedia.exe)

# Skameycka Media

A free Windows desktop app for downloading media from links, fitting files under attachment limits, and converting documents, images, video, and audio. No ads, subscriptions, or app-imposed quotas. File processing and storage stay on your PC. Downloads, previews, and yt-dlp updates require internet access.

![Skameycka Media switching between its three tabs](assets/demo.gif)

## Features

**Interface language.** Choose **RU** or **EN** in the sidebar. The interface switches immediately and remembers your preference. Selected files and settings are kept when switching.

- **Link downloader.** Paste a URL to preview the thumbnail, title, duration, and platform when available. yt-dlp supports sources including YouTube, TikTok, VK, SoundCloud, and many others. Choose the best available MP4 (up to 4K where the source offers it), a 1080p or 720p cap, or 320 kbps MP3. Downloads can be watermark-free when the source provides a clean stream. The app does not remove a watermark embedded in a video. Availability, quality, and sign-in requirements depend on the platform. [yt-dlp supported sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).
- **Smart compression.** Five starting targets for video, audio, JPG, PNG, WebP, and PDF.
  - **10 MB (Free Discord)** — a preset with room to spare. Discord's current attachment FAQ lists a base limit of up to 20 MB per file. [Discord File Attachments FAQ](https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ)
  - **25 MB (Email / Gmail)** — the combined attachment limit per message for personal Gmail accounts. Work accounts and other providers may differ. [Gmail Help](https://support.google.com/mail/answer/6584)
  - **50 MB (Nitro Basic / TG Bots)** — the limit for Discord Nitro Basic and for uploads via Telegram's cloud Bot API. A local Bot API server supports up to 2000 MB. [Discord](https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ), [Telegram Bot API](https://core.telegram.org/bots/features#local-bot-api)
  - **500 MB (Discord Nitro)** — a preset with room to spare. Discord currently lists up to 1 GB for Nitro. [Discord File Attachments FAQ](https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ)
  - **2000 MB / 2 GB (Telegram)** — the per-file limit for regular Telegram accounts. [Telegram FAQ](https://telegram.org/faq#file-sharing)

  Enter any custom target in MB, such as `2000` for standard Telegram's 2 GB per-file limit or `0.25` for 250 KB, or use a percentage of the original size. The app reports when it cannot reach the target. [Telegram FAQ](https://telegram.org/faq#file-sharing)
- **Document conversion.** Export DOCX to PDF through Microsoft Word when available, or use the offline fallback with Cyrillic support and simplified layout. Convert PDF to DOCX, TXT or Markdown to PDF, extract text, merge PDFs, and extract selected pages. Scanned PDFs require OCR before text extraction.
- **Image and media conversion.** Drag files in from Explorer. Convert images to PNG, JPG, WEBP, BMP, and ICO or combine photos into a PDF. Supported media output includes MP4, MKV, WEBM, AVI, MOV, GIF, MP3, WAV, OGG, and FLAC. Trim by start and end times in `mm:ss`. Stream-copy trimming requires matching input and output formats and follows keyframes.
- **One-click yt-dlp updates.** Update the user-local engine from the sidebar. Long-running tasks run in the background with progress and a cancel button.

## Screenshots

| Link downloader | Smart compression | Universal converter |
| --- | --- | --- |
| [![Downloader](assets/tab_downloader_en.png)](assets/tab_downloader_en.png) | [![Compressor](assets/tab_compressor_en.png)](assets/tab_compressor_en.png) | [![Converter](assets/tab_converter_en.png)](assets/tab_converter_en.png) |

## Quick Start

### Standalone EXE

Go to [Releases](https://github.com/matveqmitro-sudo/Skameycka-Media/releases), download the single [SkameyckaMedia.exe](https://github.com/matveqmitro-sudo/Skameycka-Media/releases/download/v1.0/SkameyckaMedia.exe) file, and run it. FFmpeg, yt-dlp, and all required components are built in.

> **Note — Windows SmartScreen.** This open-source app is distributed without a paid code-signing certificate. On the first launch, Windows may show a blue “Windows protected your PC” warning about an unknown publisher. If you downloaded `SkameyckaMedia.exe` from **this repository’s Releases page**, select **More info → Run anyway**. The [source code](https://github.com/matveqmitro-sudo/Skameycka-Media) is public and available for review.

### Run from source

Use Windows x64 and Python 3.13. Download the [ZIP of the main branch](https://github.com/matveqmitro-sudo/Skameycka-Media/archive/refs/heads/main.zip) or clone the repository. Both `yt-dlp.exe` and `ffmpeg.exe` are already next to `main.py`. Open the project directory, install the Python dependencies, and run the app.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The default output location is `Videos\Skameycka Media` in your home directory. Change it in the sidebar. To build the standalone executable, run `build.bat` with the dependencies installed and Python available on `PATH`, for example from the activated virtual environment.

The project is licensed under [AGPL-3.0](LICENSE). Third-party licensing and source links are listed in the [release instructions](RELEASE_INSTRUCTIONS.txt).

See [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt) for licenses, versions, and source links for the two executables checked into `main`.

## 💖 Support the Author

[Boosty](https://boosty.to/skameycka) · [Dalink](https://dalink.to/skameycka) · [Telegram](https://t.me/Skameyckka)
