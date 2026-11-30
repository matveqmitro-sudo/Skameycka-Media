[Русский](README.md) | [English](README_EN.md)

[![Download EXE (Releases)](https://img.shields.io/badge/Download_EXE-Releases-2563EB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/matveqmitro-sudo/Skameycka-Media/releases/download/v1.1/SkameyckaMedia.exe)

# Skameycka Media

Бесплатное приложение для Windows, в котором можно скачать медиа по ссылке, подогнать файл под лимит вложения и конвертировать документы, изображения, видео и аудио. Без рекламы, подписки и квот приложения. Обработка и сохранение файлов выполняются локально. Интернет нужен для загрузки медиа, предпросмотра и обновления yt-dlp.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)

![Переключение между тремя вкладками Skameycka Media](assets/demo.gif)

## Возможности

**Язык интерфейса.** В боковом меню выберите **RU** или **EN**. Язык меняется сразу и запоминается. Выбранные файлы и параметры сохраняются при переключении.

- **Загрузчик по ссылке.** Вставьте URL и посмотрите обложку, название, длительность и площадку, если эти данные доступны. Поддерживаемые yt-dlp источники включают YouTube, TikTok, VK, SoundCloud и множество других сайтов. Выбирайте лучшее доступное видео в MP4 (включая 4K, если источник предоставляет такой поток), ограничение до 1080p или 720p либо MP3 320 кбит/с. Отдельная обработка водяных знаков отсутствует: результат без водяного знака возможен, когда такой поток доступен у источника. Качество, доступность и необходимость входа зависят от площадки. [Список источников yt-dlp](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).
- **Умное сжатие.** Четыре стартовых размера для видео, аудио, JPG, PNG, WEBP и PDF.
  - **10 МБ (Discord без Nitro)** — пресет с запасом. В актуальной справке Discord указан базовый лимит до 20 МБ на файл. [Discord File Attachments FAQ](https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ)
  - **25 МБ (Почта / Gmail)** — суммарный предел вложений на письмо в личном Gmail. Для рабочих аккаунтов и других сервисов условия могут отличаться. [Справка Gmail](https://support.google.com/mail/answer/6584)
  - **50 МБ (Nitro Basic / TG-боты)** — лимит Discord Nitro Basic и отправки файлов через стандартный облачный Telegram Bot API. Локальный Bot API Server поддерживает до 2000 МБ. [Discord](https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ), [Telegram Bot API](https://core.telegram.org/bots/features#local-bot-api)
  - **100 МБ (Мессенджеры / быстрая отправка)** — ориентир по размеру для быстрой передачи. Проверьте лимит конкретного сервиса.

  В ручном режиме можно задать любой целевой размер в МБ (например, `2000` для обычного Telegram с пределом 2 ГБ на файл или `0,25` для 250 КБ) либо процент от исходного размера. Приложение сообщает, если не удаётся уложиться в цель. [Справка Telegram](https://telegram.org/faq#file-sharing)
  Эти пресеты доступны в сборке из ветки `main`. Готовый релиз v1.1 содержит прежний набор.

- **Документы.** DOCX → PDF через Microsoft Word, если он доступен, или автономный экспорт с кириллицей и упрощённой вёрсткой. PDF → DOCX, TXT/MD → PDF, извлечение текста из PDF, объединение PDF и извлечение выбранных страниц. Для текстового извлечения из сканов сначала нужно OCR.
- **Изображения, видео и аудио.** Перетащите файл из Проводника. Изображения конвертируются в PNG, JPG, WEBP, BMP и ICO. Несколько фотографий можно собрать в PDF. Медиаформаты: MP4, MKV, WEBM, AVI, MOV, GIF, MP3, WAV, OGG и FLAC. Для обрезки укажите начало и конец в формате `мм:сс`. Режим без перекодирования доступен при совпадении форматов и ориентируется на ключевые кадры.
- **Обновление в один клик.** Кнопка «Обновить yt-dlp» в сайдбаре обновляет пользовательскую копию движка. Долгие операции выполняются в фоне, прогресс и кнопка отмены доступны внизу окна.

## Скриншоты

| Загрузчик по ссылке | Умное сжатие | Универсальный конвертер |
| --- | --- | --- |
| [![Загрузчик](assets/tab_downloader.png)](assets/tab_downloader.png) | [![Сжатие](assets/tab_compressor.png)](assets/tab_compressor.png) | [![Конвертер](assets/tab_converter.png)](assets/tab_converter.png) |

## Запуск

### Готовый EXE

Перейдите в раздел [Releases](https://github.com/matveqmitro-sudo/Skameycka-Media/releases), скачайте один файл [SkameyckaMedia.exe](https://github.com/matveqmitro-sudo/Skameycka-Media/releases/download/v1.1/SkameyckaMedia.exe) и запустите его. Внутри уже вшиты FFmpeg, yt-dlp и все компоненты.

> **Примечание — Windows SmartScreen.** У этого открытого проекта пока нет платного сертификата подписи кода. При первом запуске Windows может показать синее окно «Система Windows защитила ваш компьютер» с сообщением о неизвестном издателе. Если `SkameyckaMedia.exe` скачан из раздела **Releases этого репозитория**, выберите **«Подробнее» → «Выполнить в любом случае»**. [Исходный код](https://github.com/matveqmitro-sudo/Skameycka-Media) открыт и доступен для проверки.

### Из исходников

Понадобятся Windows x64 и Python 3.13. Скачайте [ZIP с веткой main](https://github.com/matveqmitro-sudo/Skameycka-Media/archive/refs/heads/main.zip) или клонируйте репозиторий. `yt-dlp.exe` и `ffmpeg.exe` уже лежат рядом с `main.py`. Откройте папку проекта, установите зависимости и запустите программу.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

По умолчанию результаты сохраняются в `Videos\Skameycka Media` внутри домашней папки. Путь можно сменить в сайдбаре. Для сборки EXE запустите `build.bat` из окружения с установленными зависимостями и доступным через `PATH` Python, например из активированного виртуального окружения.

Проект распространяется по [AGPL-3.0](LICENSE). Условия сторонних компонентов и ссылки на исходники приведены в [инструкции к релизу](RELEASE_INSTRUCTIONS.txt).

Лицензии, версии и ссылки на исходники двух EXE из ветки `main` приведены в [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).

## 💖 Поддержать автора

Если приложение пригодилось, поставьте звезду репозиторию или выберите удобный способ поддержки.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)
