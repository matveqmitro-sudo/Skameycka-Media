[Русский](README.md) | [English](README_EN.md)

# Skameycka Media

Бесплатное приложение для Windows, в котором можно скачать медиа по ссылке, подогнать файл под лимит вложения и конвертировать документы, изображения, видео и аудио. Без рекламы, подписки и квот приложения. Обработка и сохранение файлов выполняются локально. Интернет нужен для загрузки медиа, предпросмотра и обновления yt-dlp.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)

![Переключение между тремя вкладками Skameycka Media](assets/demo.gif)

## Возможности

- **Загрузчик по ссылке.** Вставьте URL и посмотрите обложку, название, длительность и площадку, если эти данные доступны. Поддерживаемые yt-dlp источники включают YouTube, TikTok, VK, SoundCloud и множество других сайтов. Выбирайте лучшее доступное видео в MP4 (включая 4K, если источник предоставляет такой поток), ограничение до 1080p или 720p либо MP3 320 кбит/с. Отдельная обработка водяных знаков отсутствует: результат без водяного знака возможен, когда такой поток доступен у источника. Качество, доступность и необходимость входа зависят от площадки. [Список источников yt-dlp](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).
- **Умное сжатие.** Пресеты 10 МБ для небольших вложений и Discord, 25 МБ для почты и мессенджеров, 50 МБ для Telegram. Для своих задач задайте размер в МБ (например, `0,25` для 250 КБ) или долю исходного размера в процентах. Поддерживаются видео, аудио, JPG, PNG, WEBP и PDF. Приложение проверяет размер результата и сообщает, если лимит недостижим. Перед отправкой сверяйте ограничения принимающего сервиса.
- **Документы.** DOCX → PDF через Microsoft Word, если он доступен, или автономный экспорт с кириллицей и упрощённой вёрсткой. PDF → DOCX, TXT/MD → PDF, извлечение текста из PDF, объединение PDF и извлечение выбранных страниц. Для текстового извлечения из сканов сначала нужно OCR.
- **Изображения, видео и аудио.** Перетащите файл из Проводника. Изображения конвертируются в PNG, JPG, WEBP, BMP и ICO. Несколько фотографий можно собрать в PDF. Медиаформаты: MP4, MKV, WEBM, AVI, MOV, GIF, MP3, WAV, OGG и FLAC. Для обрезки укажите начало и конец в формате `мм:сс`. Режим без перекодирования доступен при совпадении форматов и ориентируется на ключевые кадры.
- **Обновление в один клик.** Кнопка «Обновить yt-dlp» в сайдбаре обновляет пользовательскую копию движка. Долгие операции выполняются в фоне, прогресс и кнопка отмены доступны внизу окна.

## Скриншоты

| Загрузчик по ссылке | Умное сжатие | Универсальный конвертер |
| --- | --- | --- |
| [![Загрузчик](assets/tab_downloader.png)](assets/tab_downloader.png) | [![Сжатие](assets/tab_compressor.png)](assets/tab_compressor.png) | [![Конвертер](assets/tab_converter.png)](assets/tab_converter.png) |

## Запуск

### Готовый EXE

Откройте [Releases](https://github.com/matveqmitro-sudo/Skameycka-Media/releases). Если там выложен `SkameyckaMedia.exe`, скачайте и запустите его. Автономная сборка включает Python, интерфейс, FFmpeg и yt-dlp. Если готового релиза ещё нет, воспользуйтесь запуском из исходников.

### Из исходников

Понадобятся Windows x64, Python 3.13 и Git. Скачайте `yt-dlp.exe` из [релизов yt-dlp](https://github.com/yt-dlp/yt-dlp/releases) и `ffmpeg.exe` из [сборки FFmpeg Essentials для Windows](https://www.gyan.dev/ffmpeg/builds/#release-builds). Положите оба файла рядом с `main.py`.

```powershell
git clone https://github.com/matveqmitro-sudo/Skameycka-Media.git
cd Skameycka-Media
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

По умолчанию результаты сохраняются в `Videos\Skameycka Media` внутри домашней папки. Путь можно сменить в сайдбаре. Для сборки EXE запустите `build.bat` из окружения с установленными зависимостями и доступным через `PATH` Python, например из активированного виртуального окружения.

Проект распространяется по [AGPL-3.0](LICENSE). Условия сторонних компонентов и ссылки на исходники приведены в [инструкции к релизу](RELEASE_INSTRUCTIONS.txt).

## 💖 Поддержать автора

Если приложение пригодилось, поставьте звезду репозиторию или выберите удобный способ поддержки.

[![Boosty](https://img.shields.io/badge/Boosty-Support-F15F2C?style=for-the-badge&logo=boosty&logoColor=white)](https://boosty.to/skameycka)
[![Dalink](https://img.shields.io/badge/Dalink-Support-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIuNSI%2BPHBhdGggZD0iTTEwIDE0bDQtNE04IDE2bC0xIDFhMyAzIDAgMCAxLTQtNGw0LTRhMyAzIDAgMCAxIDQgMG0yIDZhMyAzIDAgMCAwIDQgMGw0LTRhMyAzIDAgMCAwLTQtNGwtMSAxIi8%2BPC9zdmc%2B)](https://dalink.to/skameycka)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Skameyckka)
[![GitHub Star](https://img.shields.io/badge/GitHub-Star%20this%20repo-EAB308?style=for-the-badge&logo=github&logoColor=17212d)](https://github.com/matveqmitro-sudo/Skameycka-Media/stargazers)
