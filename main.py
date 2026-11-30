from __future__ import annotations

import json
import math
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import webbrowser
from collections import deque
from io import BytesIO
from pathlib import Path
from tkinter import Canvas, StringVar, TclError, filedialog, messagebox
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

import customtkinter as ctk
import pymupdf as fitz
from PIL import Image, ImageDraw, ImageOps, ImageTk
from tkinterdnd2 import DND_FILES, TkinterDnD

APP_NAME = "Skameycka Media"
ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
OUT = Path(os.path.join(os.path.expanduser("~"), "Videos", "Skameycka Media"))
FLAGS = getattr(subprocess, "CREATE_NO_WINDOW", 0)
BG, CARD, BLUE, TEXT, MUTED = "#0f172a", "#1e293b", "#3b82f6", "#f1f5f9", "#a9b8ce"
PURPLE = "#6d45bc"
QUALITIES = ("Лучшее видео (MP4)", "1080p (MP4)", "720p (MP4)", "Только аудио (MP3 320kbps)")
FORMATS = ("MP4", "MKV", "WEBM", "AVI", "MOV", "GIF", "MP3", "WAV", "OGG", "FLAC")
AUDIO = {"mp3": ["-c:a", "libmp3lame", "-b:a", "320k"],
         "wav": ["-c:a", "pcm_s16le"], "ogg": ["-c:a", "libvorbis", "-q:a", "5"], "flac": ["-c:a", "flac"]}




USER_TOOLS = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "MediaBox" / "tools"
JOB_STATE = threading.local()


ENGLISH = {
    'Лучшее видео (MP4)': 'Best video (MP4)',
    'Только аудио (MP3 320kbps)': 'Audio only (MP3 320 kbps)',
    'Не удалось получить сведения по этой ссылке.': 'Could not load information for this link.',
    'Площадка не вернула сведения о ролике.': 'The site did not return video information.',
    'Без названия': 'Untitled',
    'Веб-ссылка': 'Web link',
    'длительность неизвестна': 'duration unknown',
    'Проверка обновлений yt-dlp': 'Checking for yt-dlp updates',
    'Обновление yt-dlp': 'Updating yt-dlp',
    'Не удалось проверить версию yt-dlp.': 'Could not verify the yt-dlp version.',
    'рядом с программой': 'next to the app',
    'в пользовательском кэше': 'in the user cache',
    'Перетащите файл сюда или выберите вручную': 'Drop a file here or click to browse',
    'Нажмите, чтобы выбрать файл': 'Click to browse for a file',
    'Файл {0} не найден.': 'File {0} was not found.',
    'Внешняя программа не ответила вовремя.': 'The external tool did not respond in time.',
    'Внешняя программа завершилась с ошибкой.': 'The external tool exited with an error.',
    'FFmpeg не смог определить длительность файла.': 'FFmpeg could not determine the file duration.',
    'В файле нет подходящего аудио или видео.': 'The file has no usable audio or video stream.',
    'Не удалось подобрать свободное имя выходного файла.': 'Could not find an available output filename.',
    'Обработка': 'Processing',
    'Загрузка · {0} · {1}': 'Downloading · {0} · {1}',
    'Подготовка выходного файла': 'Preparing the output file',
    'Загрузка завершилась, но ожидаемый медиафайл не найден.': 'The download finished, but the expected media file was not found.',
    'Для этой длительности лимит слишком мал. Выбери больший лимит или обрежь файл.': 'The size target is too small for this duration. Increase it or trim the file.',
    'Сжатие · попытка {0}': 'Compressing · attempt {0}',
    'Первый проход': 'First pass',
    'Второй проход': 'Second pass',
    '{0} — до {1:g} КБ.{2}': '{0} — up to {1:g} KB.{2}',
    'Готовый файл не уложился в лимит. Выбери больший лимит или обрежь фрагмент.': 'The output exceeded the limit. Increase the target or trim the clip.',
    'Укажи время в формате мм:сс, например 02:15.': 'Enter time as mm:ss, for example 02:15.',
    'Начало должно быть раньше конца, а конец — в пределах файла.': 'The start must precede the end, and the end must be within the file.',
    'Копирование потоков доступно при совпадении входного и выходного форматов, кроме GIF.': 'Stream copying requires matching input and output formats and is unavailable for GIF.',
    'Для этого формата нужен входной файл с видео.': 'This format requires an input file with video.',
    'В исходном файле нет аудиодорожки.': 'The input file has no audio track.',
    'FFmpeg создал пустой файл.': 'FFmpeg created an empty file.',
    'фрагмент': 'clip',
    'конвертация': 'converted',
    'PDF · Извлечь страницы': 'PDF · Extract pages',
    'МБ (целевой размер)': 'MB (target size)',
    '% (процент от исходного веса)': '% (of original size)',
    'Укажи положительное число. Для процентов допустимо значение до 100.': 'Enter a positive number. Percentages must be 100 or less.',
    'Целевой размер меньше одного байта.': 'The target size is smaller than one byte.',
    'Для сжатия изображения выбери JPG, PNG или WEBP.': 'Choose a JPG, PNG or WebP image to compress.',
    'Исходный файл уже укладывается в лимит': 'The original file is already within the limit',
    'Изображение · масштаб {0:.0%}': 'Image · scale {0:.0%}',
    'Файл не удалось уменьшить до заданного размера. Укажи больший лимит.': 'The file could not be reduced to the target size. Increase the limit.',
    'PDF · оптимизация {0} из {1}': 'PDF · optimization {0} of {1}',
    'Сначала сними пароль с PDF.': 'Remove the PDF password first.',
    'Не удалось прочитать текст. Сохрани файл в UTF-8.': 'Could not read the text. Save the file as UTF-8.',
    'Не найден системный шрифт с кириллицей (Arial, DejaVu Sans или Segoe UI).': 'No system font with Cyrillic support was found (Arial, DejaVu Sans or Segoe UI).',
    'DOCX → PDF · автономный режим': 'DOCX → PDF · offline mode',
    'Укажи страницы, например 1,3-5.': 'Enter page numbers, for example 1,3-5.',
    'Номера страниц указываются через запятую, диапазоны — через дефис.': 'Separate pages with commas and use a hyphen for ranges.',
    'Допустимые номера страниц: от 1 до {0}.': 'Valid page numbers: 1 to {0}.',
    'Подготовка документа': 'Preparing the document',
    'Word не создал PDF.': 'Word did not create a PDF.',
    'Word недоступен · автономный режим': 'Word is unavailable · offline mode',
    'автономный режим · упрощённая вёрстка': 'offline mode · simplified layout',
    'PDF → DOCX · анализ страниц': 'PDF → DOCX · analyzing pages',
    'Текст · страница {0} из {1}': 'Text · page {0} of {1}',
    'PDF · Объединить': 'PDF · Merge',
    'Объединение · файл {0} из {1}': 'Merging · file {0} of {1}',
    'Извлечение · {0} из {1}': 'Extracting · {0} of {1}',
    'Неподдерживаемая операция с документом.': 'Unsupported document operation.',
    'Файл пуст. Для сканированного PDF сначала требуется распознавание текста.': 'The file is empty. Run OCR first for scanned PDFs.',
    'Объединённый PDF': 'Merged PDF',
    ' — результат': ' — result',
    'Фото → PDF · {0} из {1}': 'Photos → PDF · {0} of {1}',
    'Преобразование изображения': 'Converting the image',
    'Фото': 'Photos',
    '{0} — конвертация.{1}': '{0} — converted.{1}',
    'Загрузчик по ссылке': 'Link Downloader',
    'Умное сжатие': 'Smart Compression',
    'Универсальный конвертер': 'Universal Converter',
    'Готова к работе': 'Ready',
    'Открыть файл': 'Open File',
    'Открыть папку': 'Open Folder',
    'Отмена': 'Cancel',
    'Папка сохранения': 'Output Folder',
    'Обновить yt-dlp': 'Update yt-dlp',
    'Поддержать автора': 'Support the Author',
    'Адрес видео или аудио': 'Video or Audio URL',
    'Вставить': 'Paste',
    'Качество': 'Quality',
    'Скачать': 'Download',
    'ПРЕДПРОСМОТР': 'PREVIEW',
    'Вставьте ссылку на ролик': 'Paste a video link',
    'Здесь появятся название, длительность и площадка': 'The title, duration and platform will appear here',
    'Загружаем сведения…': 'Loading video information…',
    'Обложка загружается в фоне': 'Loading the thumbnail in the background',
    'Предпросмотр недоступен': 'Preview unavailable',
    'Можно попробовать скачать ролик по этой ссылке.': 'You can still try downloading from this link.',
    'Исходное видео, аудио, изображение или PDF': 'Input video, audio, image or PDF',
    'Путь к файлу': 'File path',
    'Файл для сжатия': 'File to Compress',
    'Перетащи один существующий файл.': 'Drop a single existing file.',
    "10 МБ (Discord без Nitro)": "10 MB (Free Discord)",
    "25 МБ (Почта / Gmail)": "25 MB (Email / Gmail)",
    "50 МБ (Nitro Basic / TG-боты)": "50 MB (Nitro Basic / TG Bots)",
    "500 МБ (Discord Nitro)": "500 MB (Discord Nitro)",
    "2000 МБ / 2 ГБ (Telegram)": "2000 MB / 2 GB (Telegram)",
    "Discord: пресеты 10 и 500 МБ с запасом при лимитах до 20 МБ и 1 ГБ.":
        "Discord: 10 MB and 500 MB leave headroom below the 20 MB and 1 GB limits.",
    'Ручной лимит · для килобайт укажи долю МБ, например 0,25 = 250 КБ': 'Custom limit · use a decimal for kilobytes, e.g. 0.25 MB = 250 KB',
    'Целевой размер или процент': 'Target size or percentage',
    'Сжать по заданному значению': 'Compress to Custom Target',
    'Документ, изображение, аудио или видео': 'Document, image, audio or video',
    'Файл не выбран': 'No file selected',
    'Выходной формат или действие': 'Output format or action',
    'Выбери файл': 'Choose a file',
    'Начало (мм:сс)': 'Start (mm:ss)',
    'Конец (мм:сс)': 'End (mm:ss)',
    'Без перекодирования · границы по ключевым кадрам': 'Skip re-encoding · trim at keyframes',
    'Страницы, например 1,3-5': 'Pages, e.g. 1,3-5',
    'Выполнить конвертацию': 'Convert',
    'Выбрать файл или несколько PDF / изображений': 'Select one file or multiple PDFs or images',
    'Файлы': 'Files',
    'Перетащи существующие файлы.': 'Drop existing files.',
    'Выбери один файл, несколько PDF или несколько изображений.': 'Choose one file, multiple PDFs or multiple images.',
    'Файлов выбрано: {0}': 'Files selected: {0}',
    'Буфер обмена': 'Clipboard',
    'В буфере обмена нет текста.': 'The clipboard contains no text.',
    'Выбрать видео или аудио': 'Choose a file to compress',
    'Поддерживаемые файлы': 'Supported files',
    'Все файлы': 'All files',
    'Папка сохранения: {0}': 'Output folder: {0}',
    'Папка недоступна': 'Folder Unavailable',
    'Файл недоступен': 'File Unavailable',
    'Исходный файл': 'Input File',
    'Выбери существующий файл.': 'Choose an existing file.',
    'Ссылка': 'Link',
    'Вставь корректный HTTP или HTTPS URL.': 'Paste a valid HTTP or HTTPS URL.',
    'Размер файла': 'File Size',
    'Укажи корректное число.': 'Enter a valid number.',
    'Подготовка…': 'Preparing…',
    'Отменяем…': 'Cancelling…',
    'Отмена · завершение текущего шага': 'Cancelling · waiting for the current step',
    'Готово · {0}': 'Done · {0}',
    'Готово · {0:.2f} МБ · {1}': 'Done · {0:.2f} MB · {1}',
    'Операция отменена': 'Operation cancelled',
    'Операция завершилась с ошибкой': 'Operation failed',
    'Отмени операцию или дождись её завершения.': 'Cancel the operation or wait for it to finish.',
    'Язык интерфейса': 'Interface Language',
}

LANGUAGE = "ru"
LANGUAGE_FILE = USER_TOOLS.parent / "language.txt"


def tr(message, *args):
    if LANGUAGE == "en":
        message = ENGLISH.get(message, message)
    return message.format(*args) if args else message


def original_choice(value, options):
    return next((option for option in options if value in (option, tr(option))), value)


def read_language():
    try:
        lang = LANGUAGE_FILE.read_text(encoding="utf-8").strip()
        return lang if lang in ("ru", "en") else "ru"
    except OSError:
        return "ru"


def save_language(language):
    try:
        LANGUAGE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=LANGUAGE_FILE.parent) as tmp:
            candidate = Path(tmp) / "language.txt"
            candidate.write_text(language + "\n", encoding="utf-8")
            os.replace(candidate, LANGUAGE_FILE)
    except OSError:
        # The in-session switch still works for a read-only user profile.
        pass


class Cancelled(Exception):
    pass


class Job:
    def __init__(self):
        self.lock = threading.Lock()
        self.stopped = False
        self.process = None
        self.committed = False

    def stop(self):
        with self.lock:
            if self.committed:
                return False
            self.stopped = True
            process = self.process
        if process is not None:
            threading.Thread(target=kill_tree, args=(process,), daemon=True).start()
        return True

    def check(self):
        if self.stopped:
            raise Cancelled()


def kill_tree(process):
    if process.poll() is not None:
        return
    try:
        if os.name == "nt":
            subprocess.run(["taskkill.exe", "/PID", str(process.pid), "/T", "/F"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           creationflags=FLAGS, timeout=8)
        if process.poll() is None:
            process.kill()
    except (OSError, subprocess.TimeoutExpired):
        try:
            process.kill()
        except OSError:
            pass


def spawn(args, **options):
    job = getattr(JOB_STATE, "job", None)
    if job is None:
        return subprocess.Popen(args, **options)
    with job.lock:
        job.check()
        process = subprocess.Popen(args, **options)
        job.process = process
        return process


def check_job():
    job = getattr(JOB_STATE, "job", None)
    if job is not None:
        job.check()


def valid_url(url):
    try:
        parsed = urlsplit(url)
        return parsed.scheme in ("https", "http") and bool(parsed.hostname) and not any(c.isspace() for c in url)
    except ValueError:
        return False


def preview_link(url):
    result = capture([tool("yt-dlp"), "--ignore-config", "--no-playlist", "--no-warnings",
                      "--skip-download", "--socket-timeout", "10", "--retries", "0",
                      "--encoding", "utf-8", "--dump-json", "--", url], timeout=35)
    if result.returncode:
        raise RuntimeError(tr('Не удалось получить сведения по этой ссылке.'))
    metadata = next((json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")), None)
    if not metadata:
        raise RuntimeError(tr('Площадка не вернула сведения о ролике.'))
    title = str(metadata.get("title") or tr('Без названия'))[:200]
    platform = str(metadata.get("webpage_url_domain") or metadata.get("extractor_key") or tr('Веб-ссылка'))
    platform = {"youtube.com": "YouTube", "www.youtube.com": "YouTube", "youtu.be": "YouTube",
                "tiktok.com": "TikTok", "www.tiktok.com": "TikTok", "Youtube": "YouTube",
                "TikTok": "TikTok"}.get(platform, platform[:60])
    duration = metadata.get("duration")
    if isinstance(duration, (int, float)) and math.isfinite(duration) and duration >= 0:
        hours, remainder = divmod(int(duration), 3600)
        minutes, seconds = divmod(remainder, 60)
        clock = f"{hours}:{minutes:02d}:{seconds:02d}" if hours else f"{minutes:02d}:{seconds:02d}"
    else:
        clock = tr('длительность неизвестна')
    thumb = metadata.get("thumbnail")
    image = None
    if isinstance(thumb, str) and valid_url(thumb):
        try:
            request = Request(thumb, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=8) as response:
                data = response.read(4_000_001)
            check_job()
            if len(data) <= 4_000_000:
                with Image.open(BytesIO(data)) as original:
                    image = ImageOps.fit(original.convert("RGB"), (336, 188), Image.Resampling.LANCZOS)
                    mask = Image.new("L", image.size)
                    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 335, 187), radius=20, fill=255)
                    image.putalpha(mask)
        except (OSError, ValueError, Image.DecompressionBombError):
            pass
    return title, f"{platform}  ·  {clock}", image


def portable_directory():
    return Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else ROOT


def update_ytdlp(_directory, report):
    report(.12, tr('Проверка обновлений yt-dlp'))
    source = tool("yt-dlp")
    destination = portable_directory() if getattr(sys, "frozen", False) else USER_TOOLS
    try:
        destination.mkdir(parents=True, exist_ok=True)
        staging = tempfile.TemporaryDirectory(prefix=".yt-dlp-update-", dir=destination)
    except PermissionError:
        if destination == USER_TOOLS or (destination / "yt-dlp.exe").is_file():
            raise
        destination = USER_TOOLS
        destination.mkdir(parents=True, exist_ok=True)
        staging = tempfile.TemporaryDirectory(prefix=".yt-dlp-update-", dir=destination)
    target = destination / "yt-dlp.exe"
    # Replace atomically on the same volume only after the updater succeeds.
    with staging as tmp:
        candidate = Path(tmp) / target.name
        shutil.copyfile(source, candidate)
        stream([str(candidate), "--ignore-config", "-U"], lambda _: report(.55, tr('Обновление yt-dlp')))
        version = capture([str(candidate), "--ignore-config", "--version"], timeout=15)
        if version.returncode or not version.stdout.strip():
            raise RuntimeError(tr('Не удалось проверить версию yt-dlp.'))
        job = getattr(JOB_STATE, "job", None)
        if job is None:
            os.replace(candidate, target)
        else:
            with job.lock:
                job.check()
                os.replace(candidate, target)
                job.committed = True
    location = tr('рядом с программой') if destination != USER_TOOLS else tr('в пользовательском кэше')
    return None, f"yt-dlp · {version.stdout.strip().splitlines()[-1]} · {location}"



def app_art(size=256):
    canvas = Image.new("RGBA", (size, size))
    s = size / 256
    coords = lambda *values: tuple(round(value * s) for value in values)
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(coords(12, 12, 244, 244), radius=round(54*s),
                           fill="#101a30", outline="#334668", width=max(1, round(4*s)))
    draw.ellipse(coords(49, 49, 207, 207), outline="#273a60", width=max(1, round(3*s)))
    mask = Image.new("L", canvas.size)
    ImageDraw.Draw(mask).polygon([coords(99, 73), coords(99, 183), coords(183, 128)], fill=255)
    gradient = Image.new("RGBA", canvas.size)
    grad_draw = ImageDraw.Draw(gradient)
    for x in range(size):
        ratio = x / max(1, size-1)
        grad_draw.line((x, 0, x, size), fill=(round(56+107*ratio), round(167-78*ratio), 255, 255))
    canvas.paste(gradient, (0, 0), mask)
    draw.ellipse(coords(176, 55, 187, 66), fill="#a688ff")
    return canvas


def make_icon(path):
    app_art().save(path, format="ICO", sizes=[(i, i) for i in (16, 24, 32, 48, 64, 128, 256)])


def glyph(name, color="#e2ecff"):
    image = Image.new("RGBA", (60, 60))
    draw = ImageDraw.Draw(image)
    strokes = {
        "download": [((30, 8), (30, 36)), ((19, 26), (30, 37), (41, 26)),
                     ((12, 39), (12, 49), (48, 49), (48, 39))],
        "compress": [((10, 10), (25, 25)), ((17, 25), (25, 25), (25, 17)),
                     ((50, 50), (35, 35)), ((43, 35), (35, 35), (35, 43))],
        "convert": [((10, 23), (49, 23)), ((41, 14), (50, 23), (41, 32)),
                    ((50, 38), (11, 38)), ((19, 29), (10, 38), (19, 47))],
        "paste": [((24, 15), (16, 15), (16, 50), (45, 50), (45, 15), (37, 15)),
                  ((23, 12), (37, 12), (37, 21), (23, 21), (23, 12)),
                  ((23, 32), (38, 32)), ((23, 40), (34, 40))],
        "clear": [((18, 18), (42, 42)), ((42, 18), (18, 42))],
        "folder": [((9, 47), (9, 16), (25, 16), (30, 22), (51, 22), (51, 47), (9, 47))],
        "update": [((43, 10), (49, 19), (38, 19))],
    }
    if name == "boosty":
        draw.polygon(((32, 6), (50, 6), (34, 31), (45, 31), (19, 54), (25, 35), (15, 35)), fill=color)
    elif name == "dalink":
        draw.ellipse((9, 15, 33, 37), outline=color, width=5)
        draw.ellipse((27, 24, 51, 46), outline=color, width=5)
        draw.line(((23, 38), (37, 23)), fill=color, width=5)
    else:
        for stroke in strokes[name]:
            draw.line(stroke, fill=color, width=4, joint="curve")
        if name == "update":
            draw.arc((12, 12, 48, 48), 20, 307, fill=color, width=4)
    return image


class DropCard(Canvas, TkinterDnD.DnDWrapper):
    def __init__(self, parent, choose, on_drop, dnd_ready, *, height=116):
        super().__init__(parent, height=height, bg=CARD, highlightthickness=0, cursor="hand2",
                         takefocus=True)
        self.hint = (tr('Перетащите файл сюда или выберите вручную') if dnd_ready
                     else tr('Нажмите, чтобы выбрать файл'))
        self.highlighted = False
        self.icon = ImageTk.PhotoImage(glyph("download", "#72aaff").resize((27, 27)), master=self)
        self.bind("<Configure>", self.draw)
        self.bind("<Button-1>", lambda _: choose())
        self.bind("<Return>", lambda _: choose())
        self.bind("<space>", lambda _: choose())
        self.bind("<FocusIn>", lambda _: self.mark(True))
        self.bind("<FocusOut>", lambda _: self.mark(False))
        if dnd_ready:
            self.drop_target_register(DND_FILES)
            self.dnd_bind("<<DropEnter>>", lambda _: self.mark(True))
            self.dnd_bind("<<DropLeave>>", lambda _: self.mark(False))

            def dropped(event):
                self.mark(False)
                parts = self.tk.splitlist(event.data)
                paths = tuple(Path(part) for part in parts)
                if paths:
                    on_drop(paths)
                return "copy"
            self.dnd_bind("<<Drop>>", dropped)

    def mark(self, active):
        self.highlighted = active
        self.draw()
        return "copy"

    def draw(self, _event=None):
        self.delete("all")
        width, height = self.winfo_width(), self.winfo_height()
        if width < 10:
            return
        self.create_rectangle(2, 2, width-3, height-3, dash=(6, 4), width=2,
                              outline=BLUE if self.highlighted else "#557196",
                              fill="#243955" if self.highlighted else "#18263c")
        if height < 64:
            self.create_image(24, height / 2, image=self.icon)
            self.create_text(45, height / 2, text=self.hint, width=max(1, width - 55),
                             fill=TEXT, font=("Segoe UI", 10, "bold"), anchor="w")
        else:
            self.create_image(width / 2, height * .31, image=self.icon)
            self.create_text(width / 2, height * .68, text=self.hint, width=max(1, width - 24),
                             fill=TEXT, font=("Segoe UI", 10, "bold"), justify="center")



def tool(name):
    filename = name + ".exe"
    paths = [ROOT / filename]
    if name == "yt-dlp":
        paths.insert(0, USER_TOOLS / filename)
        if getattr(sys, "frozen", False):
            paths.insert(0, portable_directory() / filename)
    elif getattr(sys, "frozen", False):
        paths.append(portable_directory() / filename)
    for path in paths:
        if path.is_file():
            return str(path)
    raise RuntimeError(tr('Файл {0} не найден.', filename))



def capture(args, timeout=60):
    with spawn(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8",
               errors="replace", creationflags=FLAGS) as proc:
        try:
            stdout, _ = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            kill_tree(proc)
            proc.communicate()
            check_job()
            raise RuntimeError(tr('Внешняя программа не ответила вовремя.')) from None
        check_job()
        return subprocess.CompletedProcess(args, proc.returncode, stdout)


def stream(args, on_line):
    tail = deque(maxlen=12)
    with spawn(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          encoding="utf-8", errors="replace", creationflags=FLAGS,
                          bufsize=1) as proc:
        for line in proc.stdout:
            line = line.strip()
            if line:
                tail.append(line)
                try:
                    on_line(line)
                except Cancelled:
                    pass
        proc.wait()
        check_job()
        if proc.returncode:
            raise RuntimeError("\n".join(tail) or tr('Внешняя программа завершилась с ошибкой.'))


def media_info(path):
    result = capture([tool("ffmpeg"), "-hide_banner", "-i", str(path)])
    text = result.stdout
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
    if not match:
        raise ValueError(tr('FFmpeg не смог определить длительность файла.'))
    hours, minutes, seconds = map(float, match.groups())
    duration = hours * 3600 + minutes * 60 + seconds
    video = any("Video:" in line and "attached pic" not in line
                for line in text.splitlines() if "Stream #" in line)
    audio = bool(re.search(r"Stream #.*Audio:", text))
    if duration <= 0 or not (video or audio):
        raise ValueError(tr('В файле нет подходящего аудио или видео.'))
    return duration, video, audio


def publish(path, directory, name):
    destination = directory / name
    # Reserve the destination atomically so concurrent instances never overwrite it.
    for index in range(1, 10000):
        if index > 1:
            target = destination.with_stem(f"{destination.stem} ({index})")
        else:
            target = destination
        try:
            with target.open("xb"):
                pass
        except FileExistsError:
            continue
        try:
            job = getattr(JOB_STATE, "job", None)
            if job is None:
                os.replace(path, target)
            else:
                with job.lock:
                    job.check()
                    os.replace(path, target)
                    job.committed = True
        except (OSError, Cancelled):
            target.unlink(missing_ok=True)
            raise
        return target
    raise RuntimeError(tr('Не удалось подобрать свободное имя выходного файла.'))


def ffmpeg(args, duration, report, start=0, span=1, label="Обработка"):
    label = tr(label)

    def parse(line):
        if line.startswith("out_time_us="):
            value = line.partition("=")[2]
            if value.lstrip("-").isdigit():
                fraction = max(0, min(1, int(value) / 1_000_000 / duration))
                report(start + span * fraction, f"{label} · {fraction:.0%}")
    stream([tool("ffmpeg"), "-hide_banner", "-nostdin", "-y", "-loglevel", "error",
            "-progress", "pipe:1", "-nostats", *args], parse)


def download(url, quality, directory, report):
    executable = tool("yt-dlp")
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        stage = Path(tmp)
        args = [executable, "--ignore-config", "--no-playlist", "--newline", "--no-colors",
                "--encoding", "utf-8", "--windows-filenames", "--ffmpeg-location", tool("ffmpeg"),
                "--progress-template", "download:MEDIABOX|%(progress._percent_str)s|%(progress._speed_str)s",
                "-o", str(stage / "%(title).100s [%(id)s].%(ext)s")]
        if quality == QUALITIES[3]:
            args += ["-f", "bestaudio/best", "-x", "--audio-format", "mp3", "--audio-quality", "320K"]
            extension = ".mp3"
        else:
            height = {QUALITIES[1]: "[height<=1080]", QUALITIES[2]: "[height<=720]"}.get(quality, "")
            args += ["-f", f"bv{height}+ba/b{height}", "--merge-output-format", "mp4/mkv",
                     "--recode-video", "mp4"]
            extension = ".mp4"
        previous = 0.0

        def parse(line):
            nonlocal previous
            if line.startswith("MEDIABOX|"):
                _, percent, speed = line.split("|", 2)
                match = re.search(r"\d+(?:\.\d+)?", percent)
                if match:
                    fraction = min(.96, float(match.group()) / 100)
                    previous = max(previous, fraction)
                    report(previous, tr('Загрузка · {0} · {1}', percent.strip(), speed.strip()))
            elif line.startswith(("[Merger]", "[ExtractAudio]", "[VideoConvertor]")):
                report(.97, tr('Подготовка выходного файла'))

        stream(args + ["--", url], parse)
        files = [p for p in stage.iterdir() if p.is_file() and p.suffix.lower() == extension]
        if len(files) != 1 or not files[0].stat().st_size:
            raise RuntimeError(tr('Загрузка завершилась, но ожидаемый медиафайл не найден.'))
        return publish(files[0], directory, files[0].name)


def compress(path, megabytes, directory, report, *, byte_limit=None):
    duration, video, audio = media_info(path)
    limit = int(megabytes * 1_000_000) if byte_limit is None else byte_limit
    budget = int(min(limit * .95, path.stat().st_size * .92) * 8 / duration / 1000)
    if limit * .95 * 8 / duration / 1000 < (28 if video else 10):
        raise ValueError(tr('Для этой длительности лимит слишком мал. Выбери больший лимит или обрежь файл.'))
    budget = max(28 if video else 10, budget)
    ext = "mp4" if video else "ogg"
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        stage = Path(tmp)
        target = stage / f"result.{ext}"
        for attempt in range(4):
            report(0, tr('Сжатие · попытка {0}', attempt + 1))
            common = ["-i", str(path), "-map_metadata", "-1", "-map_chapters", "-1"]
            if video:
                audio_rate = min(96, max(16, budget // 5)) if audio else 0
                video_rate = max(16, budget - audio_rate)
                max_height = 360 if video_rate < 250 else 540 if video_rate < 650 else 1080
                filters = f"scale=-2:trunc(min(ih\\,{max_height})/2)*2"
                if video_rate < 140:
                    filters += ",fps=20"
                encoding = ["-map", "0:V:0", "-vf", filters, "-c:v", "libx264",
                            "-preset", "medium", "-pix_fmt", "yuv420p", "-b:v", f"{video_rate}k",
                            "-passlogfile", str(stage / "x264")]
                ffmpeg([*common, *encoding, "-pass", "1", "-an", "-f", "null", os.devnull],
                       duration, report, span=.5, label=tr('Первый проход'))
                sound = ["-map", "0:a:0", "-c:a", "aac", "-b:a", f"{audio_rate}k"] if audio else ["-an"]
                ffmpeg([*common, *encoding, "-pass", "2", *sound,
                        "-movflags", "+faststart", str(target)],
                       duration, report, start=.5, span=.49, label=tr('Второй проход'))
            else:
                ffmpeg([*common, "-map", "0:a:0", "-c:a", "libopus",
                        "-b:a", f"{min(budget, 256)}k", "-vbr", "off", str(target)],
                       duration, report, span=.99)
            size = target.stat().st_size
            if 0 < size <= limit:
                return publish(target, directory, tr('{0} — до {1:g} КБ.{2}', path.stem, limit / 1000, ext))
            budget = math.floor(budget * min(.9, limit / max(size, 1) * .93))
        raise RuntimeError(tr('Готовый файл не уложился в лимит. Выбери больший лимит или обрежь фрагмент.'))


def parse_time(value):
    if not value.strip():
        return None
    match = re.fullmatch(r"(\d+):([0-5]\d)", value.strip())
    if not match:
        raise ValueError(tr('Укажи время в формате мм:сс, например 02:15.'))
    return int(match[1]) * 60 + int(match[2])


def convert(path, fmt, begin, end, copy_streams, directory, report):
    duration, video, audio = media_info(path)
    start = parse_time(begin) or 0
    stop = parse_time(end)
    if stop is None:
        stop = duration
    if not start < stop <= duration + .05:
        raise ValueError(tr('Начало должно быть раньше конца, а конец — в пределах файла.'))
    if copy_streams and (path.suffix.lower() != "." + fmt or fmt == "gif"):
        raise ValueError(tr('Копирование потоков доступно при совпадении входного и выходного форматов, кроме GIF.'))
    if not copy_streams and fmt in ("mp4", "mkv", "webm", "avi", "mov", "gif") and not video:
        raise ValueError(tr('Для этого формата нужен входной файл с видео.'))
    if fmt in AUDIO and not audio:
        raise ValueError(tr('В исходном файле нет аудиодорожки.'))
    if copy_streams:
        encoding = ["-map", "0:a:0" if fmt in AUDIO else "0:V:0"]
        if fmt not in AUDIO:
            encoding += ["-map", "0:a:0?"]
        encoding += ["-c", "copy", "-avoid_negative_ts", "make_zero"]
    elif fmt in AUDIO:
        encoding = ["-map", "0:a:0", *AUDIO[fmt]]
    elif fmt == "gif":
        encoding = ["-filter_complex",
                    "[0:V:0]fps=12,scale='min(540,iw)':-1:flags=lanczos,split[a][b];"
                    "[a]palettegen[p];[b][p]paletteuse", "-an", "-loop", "0"]
    elif fmt == "webm":
        encoding = ["-map", "0:V:0", "-map", "0:a:0?", "-c:v", "libvpx-vp9",
                    "-crf", "33", "-b:v", "0", "-c:a", "libopus"]
    elif fmt == "avi":
        encoding = ["-map", "0:V:0", "-map", "0:a:0?", "-c:v", "mpeg4", "-q:v", "4",
                    "-c:a", "libmp3lame", "-b:a", "128k"]
    else:
        encoding = ["-map", "0:V:0", "-map", "0:a:0?", "-c:v", "libx264",
                    "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-pix_fmt", "yuv420p",
                    "-preset", "fast", "-crf", "21", "-c:a", "aac"]
        if fmt == "mp4":
            encoding += ["-movflags", "+faststart"]
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        output = Path(tmp) / f"result.{fmt}"
        ffmpeg(["-ss", str(start), "-i", str(path), "-t", str(stop-start), *encoding, str(output)],
               stop-start, report)
        if not output.stat().st_size:
            raise RuntimeError(tr('FFmpeg создал пустой файл.'))
        return publish(output, directory, f"{path.stem} — {(tr('фрагмент') if begin or end else tr('конвертация'))}.{fmt}")




IMAGE_EXTS = {"jpg", "jpeg", "png", "webp", "bmp", "ico"}
DOC_FORMATS = {
    "docx": ("PDF",), "txt": ("PDF",), "md": ("PDF",),
    "pdf": ("DOCX", "TXT", "PDF · Извлечь страницы"),
}
IMAGE_FORMATS = ("PNG", "JPG", "WEBP", "BMP", "ICO", "PDF")
MB_UNITS = ("МБ (целевой размер)", "% (процент от исходного веса)")


def extension(path):
    return Path(path).suffix.lower().lstrip(".")


def open_image(path):
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).copy()


def rgb(image):
    if image.mode in ("RGBA", "LA") or "transparency" in image.info:
        layer = image.convert("RGBA")
        base = Image.new("RGB", layer.size, "white")
        base.paste(layer, mask=layer.getchannel("A"))
        return base
    return image.convert("RGB")


def target_bytes(path, value, percent=False):
    if not math.isfinite(value) or value <= 0 or (percent and value > 100):
        raise ValueError(tr('Укажи положительное число. Для процентов допустимо значение до 100.'))
    amount = math.floor(path.stat().st_size * (value / 100) if percent else value * 1_000_000)
    if amount < 1:
        raise ValueError(tr('Целевой размер меньше одного байта.'))
    return amount


def compress_asset(path, limit, directory, report):
    suffix = extension(path)
    if suffix not in IMAGE_EXTS | {"pdf"}:
        return compress(path, limit / 1_000_000, directory, report, byte_limit=limit)
    if suffix not in {"jpg", "jpeg", "png", "webp", "pdf"}:
        raise ValueError(tr('Для сжатия изображения выбери JPG, PNG или WEBP.'))
    fmt = "jpg" if suffix == "jpeg" else suffix
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        target = Path(tmp) / ("result." + fmt)
        if path.stat().st_size <= limit:
            report(.9, tr('Исходный файл уже укладывается в лимит'))
            shutil.copyfile(path, target)
        elif fmt == "pdf":
            compress_pdf(path, target, limit, report)
        else:
            image = open_image(path)
            alpha = "A" in image.getbands() or "transparency" in image.info
            image = image.convert("RGBA") if alpha and fmt != "jpg" else rgb(image)
            scales = (1, .85, .7, .55, .4, .3, .2, .12, .07, .03, .01, .003)
            for index, scale in enumerate(scales):
                report(index / len(scales), tr('Изображение · масштаб {0:.0%}', scale))
                size = tuple(max(1, round(d * scale)) for d in image.size)
                resized = image if size == image.size else image.resize(size, Image.Resampling.LANCZOS)
                if fmt == "png":
                    for colors in (None, 192, 96, 48, 24, 8):
                        candidate = resized if colors is None else resized.quantize(
                            colors=colors, method=Image.Quantize.FASTOCTREE)
                        candidate.save(target, "PNG", optimize=True)
                        if target.stat().st_size <= limit:
                            break
                else:
                    for quality in (92, 82, 70, 56, 42, 28, 16, 5):
                        resized.save(target, "JPEG" if fmt == "jpg" else "WEBP",
                                     quality=quality, optimize=True)
                        if target.stat().st_size <= limit:
                            break
                if target.stat().st_size <= limit:
                    break
        if not target.is_file() or not 0 < target.stat().st_size <= limit:
            raise RuntimeError(tr('Файл не удалось уменьшить до заданного размера. Укажи больший лимит.'))
        return publish(target, directory, tr('{0} — до {1:g} КБ.{2}', path.stem, limit / 1000, fmt))


def compress_pdf(path, target, limit, report):
    profiles = ((0, 0), (1600, 78), (1200, 62), (850, 48), (600, 34), (360, 22), (190, 12))
    for index, (edge, quality) in enumerate(profiles):
        report(index / len(profiles), tr('PDF · оптимизация {0} из {1}', index + 1, len(profiles)))
        with fitz.open(path) as doc:
            if doc.needs_pass:
                raise ValueError(tr('Сначала сними пароль с PDF.'))
            seen = set()
            if edge:
                for page in doc:
                    for xref, mask, *_ in page.get_images():
                        if xref in seen or mask or xref <= 0:
                            continue
                        seen.add(xref)
                        source = doc.extract_image(xref)
                        if not source or source.get("smask"):
                            continue
                        with Image.open(BytesIO(source["image"])) as opened:
                            if opened.mode not in ("RGB", "CMYK", "L"):
                                continue
                            image = opened.convert("RGB")
                            image.thumbnail((edge, edge), Image.Resampling.LANCZOS)
                            data = BytesIO()
                            image.save(data, "JPEG", quality=quality, optimize=True)
                        if data.tell() < len(source["image"]):
                            page.replace_image(xref, stream=data.getvalue())
            doc.save(target, garbage=4, deflate=True, use_objstms=1)
        if target.stat().st_size <= limit:
            return


def read_text(path):
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "cp1251"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise ValueError(tr('Не удалось прочитать текст. Сохрани файл в UTF-8.'))


def render_document(source, output, report):
    from html import escape
    from docx import Document
    from docx.table import Table as DocTable
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    system = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    regular = next((system / name for name in ("arial.ttf", "DejaVuSans.ttf", "segoeui.ttf")
                    if (system / name).is_file()), None)
    if regular is None:
        raise RuntimeError(tr('Не найден системный шрифт с кириллицей (Arial, DejaVu Sans или Segoe UI).'))
    bold = system / "arialbd.ttf" if regular.name == "arial.ttf" else regular
    if not bold.is_file():
        bold = regular
    pdfmetrics.registerFont(TTFont("MediaBoxText", str(regular)))
    pdfmetrics.registerFont(TTFont("MediaBoxHeading", str(bold)))
    normal = ParagraphStyle("Text", fontName="MediaBoxText", fontSize=10.5, leading=15,
                            spaceAfter=6, alignment=TA_LEFT)
    heading = ParagraphStyle("Heading", parent=normal, fontName="MediaBoxHeading",
                             fontSize=15, leading=20, spaceBefore=8)
    pdf_doc = SimpleDocTemplate(str(output), leftMargin=42, rightMargin=42,
                                topMargin=44, bottomMargin=44)
    story = []

    def paragraph(text, style=normal):
        return Paragraph(escape(text).replace("\n", "<br/>") or "&#160;", style)

    if extension(source) == "docx":
        content = list(Document(str(source)).iter_inner_content())
        for i, block in enumerate(content):
            if isinstance(block, DocTable):
                cells = [[paragraph(cell.text) for cell in row.cells] for row in block.rows]
                if cells and any(cells):
                    columns = max(map(len, cells))
                    table = Table(cells, colWidths=[(pdf_doc.width - 12) / columns] * columns,
                                  splitByRow=True, splitInRow=True)
                    table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .35, colors.lightgrey),
                                               ("VALIGN", (0, 0), (-1, -1), "TOP")]))
                    story.extend((table, Spacer(1, 8)))
            else:
                style_name = block.style.name if block.style else ""
                story.append(paragraph(block.text, heading if style_name.startswith(("Heading", "Title")) else normal))
            report(.3 + .5 * (i + 1) / max(1, len(content)), tr('DOCX → PDF · автономный режим'))
    else:
        lines = read_text(source).splitlines()
        for line in lines:
            title = re.match(r"^#{1,6}\s+(.+)$", line) if extension(source) == "md" else None
            story.append(paragraph(title[1], heading) if title else paragraph(line))
    pdf_doc.build(story or [paragraph("")])


def pages_from(text, count):
    if not text.strip():
        raise ValueError(tr('Укажи страницы, например 1,3-5.'))
    pages = []
    for span in text.replace(" ", "").split(","):
        match = re.fullmatch(r"(\d+)(?:-(\d+))?", span)
        if not match:
            raise ValueError(tr('Номера страниц указываются через запятую, диапазоны — через дефис.'))
        low, high = int(match[1]), int(match[2] or match[1])
        if not 1 <= low <= high <= count:
            raise ValueError(tr('Допустимые номера страниц: от 1 до {0}.', count))
        pages.extend(range(low - 1, high))
    return list(dict.fromkeys(pages))


def convert_document(paths, fmt, pages, directory, report):
    source = paths[0]
    source_fmt = extension(source)
    mode = ""
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        work = Path(tmp)
        suffix = "pdf" if fmt.startswith("PDF") else fmt.lower()
        target = work / ("result." + suffix)
        report(.08, tr('Подготовка документа'))
        if source_fmt == "docx" and fmt == "PDF":
            try:
                import pythoncom
                from docx2pdf import convert as word_convert
                pythoncom.CoInitialize()
                try:
                    # Use a staged copy because Word can open source files in protected view.
                    staged_source = work / "source.docx"
                    shutil.copyfile(source, staged_source)
                    report(.3, "DOCX → PDF · Microsoft Word")
                    word_convert(str(staged_source), str(target), keep_active=True)
                    if not target.is_file() or not target.stat().st_size:
                        raise RuntimeError(tr('Word не создал PDF.'))
                finally:
                    pythoncom.CoUninitialize()
                mode = "Microsoft Word"
            except Exception:
                target.unlink(missing_ok=True)
                report(.3, tr('Word недоступен · автономный режим'))
                render_document(source, target, report)
                mode = tr('автономный режим · упрощённая вёрстка')
        elif source_fmt in ("txt", "md") and fmt == "PDF":
            render_document(source, target, report)
        elif source_fmt == "pdf" and fmt == "DOCX":
            from pdf2docx import Converter
            report(.25, tr('PDF → DOCX · анализ страниц'))
            converter = Converter(str(source))
            try:
                converter.convert(str(target), multi_processing=False)
            finally:
                converter.close()
        elif source_fmt == "pdf" and fmt == "TXT":
            with fitz.open(source) as doc, target.open("w", encoding="utf-8") as stream:
                for i, page in enumerate(doc):
                    stream.write(page.get_text(sort=True) + "\n")
                    report(.1 + .85 * (i + 1) / len(doc), tr('Текст · страница {0} из {1}', i + 1, len(doc)))
        else:
            with fitz.open() as merged:
                if fmt == "PDF · Объединить":
                    for i, path in enumerate(paths):
                        with fitz.open(path) as doc:
                            merged.insert_pdf(doc)
                        report(.1 + .85 * (i + 1) / len(paths), tr('Объединение · файл {0} из {1}', i + 1, len(paths)))
                elif fmt == "PDF · Извлечь страницы":
                    with fitz.open(source) as doc:
                        chosen = pages_from(pages, len(doc))
                        for i, page in enumerate(chosen):
                            merged.insert_pdf(doc, from_page=page, to_page=page)
                            report(.1 + .85 * (i + 1) / len(chosen), tr('Извлечение · {0} из {1}', i + 1, len(chosen)))
                else:
                    raise ValueError(tr('Неподдерживаемая операция с документом.'))
                merged.save(target, garbage=4, deflate=True)
        if not target.is_file() or not target.stat().st_size:
            raise RuntimeError(tr('Файл пуст. Для сканированного PDF сначала требуется распознавание текста.'))
        name = tr('Объединённый PDF') if len(paths) > 1 else source.stem + tr(' — результат')
        return publish(target, directory, f"{name}.{suffix}"), mode


def convert_image(paths, fmt, directory, report):
    with tempfile.TemporaryDirectory(prefix=".mediabox-", dir=directory) as tmp:
        target = Path(tmp) / f"result.{fmt.lower()}"
        if fmt == "PDF":
            images = []
            for i, path in enumerate(paths):
                images.append(rgb(open_image(path)))
                report(.1 + .75 * (i + 1) / len(paths), tr('Фото → PDF · {0} из {1}', i + 1, len(paths)))
            images[0].save(target, "PDF", save_all=True, append_images=images[1:], resolution=120)
        else:
            report(.3, tr('Преобразование изображения'))
            image = open_image(paths[0])
            if fmt in ("JPG", "BMP"):
                image = rgb(image)
            if fmt == "JPG":
                image.save(target, "JPEG", quality=92, optimize=True)
            elif fmt == "ICO":
                image = image.convert("RGBA")
                image.thumbnail((256, 256), Image.Resampling.LANCZOS)
                icon = Image.new("RGBA", (256, 256))
                icon.paste(image, ((256 - image.width) // 2, (256 - image.height) // 2))
                icon.save(target, "ICO", sizes=[(i, i) for i in (16, 24, 32, 48, 64, 128, 256)])
            else:
                if fmt == "WEBP" and image.mode not in ("RGB", "RGBA"):
                    image = image.convert("RGBA")
                image.save(target, fmt, **({"quality": 92} if fmt == "WEBP" else {}))
        label = tr('Фото') if len(paths) > 1 else paths[0].stem
        return publish(target, directory, tr('{0} — конвертация.{1}', label, fmt.lower()))



class SkameyckaMedia(ctk.CTk, TkinterDnD.DnDWrapper):
    def __init__(self):
        super().__init__(fg_color=BG)
        self.title(APP_NAME)
        icon = ROOT / "app.ico"
        if icon.is_file():
            self.iconbitmap(default=str(icon))
        try:
            self.TkdndVersion = TkinterDnD._require(self)
            self.dnd_ready = True
        except RuntimeError:
            self.dnd_ready = False
        self.icons = {name: ctk.CTkImage(glyph(name), size=(16, 16))
                      for name in ("download", "compress", "convert", "paste", "clear", "folder",
                                   "update", "boosty", "dalink")}
        self.preview_token = 0
        self.preview_timer = None
        self.preview_job = None
        self.job = None
        self.geometry("1040x690")
        self.minsize(820, 560)
        self.events = queue.Queue()
        self.busy = False
        self.last = None
        self.directory = OUT
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.build_interface()
        self.after(80, self.drain)

    def build_interface(self):
        self.buttons = []
        self.panels = []
        self.nav = []
        sidebar = self.sidebar = ctk.CTkFrame(self, width=234, corner_radius=0, fg_color="#141e33")
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        self.brand = ctk.CTkImage(app_art(), size=(38, 38))
        ctk.CTkLabel(sidebar, text=APP_NAME.replace(" ", "\n", 1), justify="left",
                     text_color=TEXT, image=self.brand, compound="left", padx=8,
                     font=ctk.CTkFont(size=18, weight="bold")).pack(padx=22, pady=(27, 24), anchor="w")
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.pack(side="left", fill="both", expand=True, padx=26, pady=22)
        pages = [(tr('Загрузчик по ссылке'), self.download_panel),
                 (tr('Умное сжатие'), self.compress_panel),
                 (tr('Универсальный конвертер'), self.convert_panel)]
        for index, (title, setup) in enumerate(pages):
            icon_name = ("download", "compress", "convert")[index]
            button = ctk.CTkButton(sidebar, text=title, image=self.icons[icon_name], anchor="w", height=44, fg_color="transparent",
                                   hover_color=CARD, command=lambda i=index: self.switch(i))
            button.pack(fill="x", padx=12, pady=4)
            self.nav.append(button)
            panel = ctk.CTkScrollableFrame(self.body, fg_color=BG, corner_radius=0)
            self.panels.append(panel)
            ctk.CTkLabel(panel, text=title, text_color=TEXT,
                         font=ctk.CTkFont(size=28, weight="bold")).pack(anchor="w", pady=(4, 7 if index == 1 else 17), padx=4)
            setup(panel)
        language_row = ctk.CTkFrame(sidebar, fg_color="transparent")
        language_row.pack(fill="x", padx=12, pady=(17, 7))
        ctk.CTkLabel(language_row, text=tr("Язык интерфейса"), text_color=MUTED,
                     font=ctk.CTkFont(size=11)).pack(anchor="w", padx=2, pady=(0, 3))
        self.language_selector = ctk.CTkSegmentedButton(language_row, values=["RU", "EN"],
                selected_color=BLUE, selected_hover_color="#245fc1", unselected_color=CARD,
                command=self.request_language)
        self.language_selector.set(LANGUAGE.upper())
        self.language_selector.pack(fill="x")
        self.buttons.append(self.language_selector)
        self.sidebar_footer(sidebar)
        footer = ctk.CTkFrame(self.body, fg_color=CARD)
        footer.pack(side="bottom", fill="x", pady=(12, 0))
        footer.grid_columnconfigure(0, weight=1)
        self.status = ctk.CTkLabel(footer, text=tr('Готова к работе'), text_color=MUTED, anchor="w")
        self.status.grid(row=0, column=0, columnspan=4, sticky="ew", padx=14, pady=(8, 0))
        footer.bind("<Configure>", lambda e: self.status.configure(wraplength=max(200, e.width - 30)))
        self.progress = ctk.CTkProgressBar(footer, progress_color=BLUE)
        self.progress.grid(row=1, column=0, sticky="ew", padx=14, pady=10)
        self.progress.set(0)
        self.open_file_button = ctk.CTkButton(footer, text=tr('Открыть файл'), width=94, state="disabled",
                                             fg_color=PURPLE, command=self.open_file)
        self.open_file_button.grid(row=1, column=1, padx=4, pady=8)
        self.open_button = ctk.CTkButton(footer, text=tr('Открыть папку'), width=94, state="disabled",
                                        fg_color=PURPLE, command=self.open_folder)
        self.open_button.grid(row=1, column=2, padx=4, pady=8)
        self.cancel_button = ctk.CTkButton(footer, text=tr('Отмена'), width=74, fg_color="#704060",
                                          hover_color="#8c486f", command=self.cancel)
        self.cancel_button.grid(row=1, column=3, padx=(4, 10), pady=8)
        self.cancel_button.grid_remove()
        self.switch(0)

    def switch(self, index):
        self.active_tab = index
        for i, panel in enumerate(self.panels):
            panel.pack_forget()
            self.nav[i].configure(fg_color=CARD if i == index else "transparent")
        self.panels[index].pack(fill="both", expand=True)

    def card(self, panel):
        card = ctk.CTkFrame(panel, fg_color=CARD, corner_radius=14)
        card.pack(fill="x", padx=4, pady=5)
        return card

    def label(self, parent, text):
        ctk.CTkLabel(parent, text=text, text_color=MUTED, justify="left").pack(anchor="w", padx=18, pady=(13, 5))

    def entry(self, parent, placeholder):
        entry = ctk.CTkEntry(parent, placeholder_text=placeholder, height=39, fg_color=BG)
        entry.pack(fill="x", padx=18, pady=4)
        return entry

    def action(self, parent, text, callback):
        button = ctk.CTkButton(parent, text=text, height=42, fg_color=BLUE,
                               hover_color="#245fc1", text_color="#091424", command=callback)
        button.pack(fill="x", padx=18, pady=7)
        self.buttons.append(button)

    def sidebar_footer(self, sidebar):
        bottom = ctk.CTkFrame(sidebar, fg_color="transparent")
        bottom.pack(side="bottom", fill="x", padx=12, pady=(0, 14))
        settings = ctk.CTkFrame(bottom, fg_color=CARD, corner_radius=12)
        settings.pack(fill="x", pady=(0, 10))
        ctk.CTkLabel(settings, text=tr('Папка сохранения'), font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=TEXT).pack(anchor="w", padx=11, pady=(8, 0))
        self.directory_label = ctk.CTkLabel(settings, text=str(self.directory), wraplength=178,
                                            justify="left", text_color=MUTED, font=ctk.CTkFont(size=11))
        self.directory_label.pack(anchor="w", padx=11, pady=(2, 5))
        ctk.CTkButton(settings, text=tr('Папка сохранения'), image=self.icons["folder"], anchor="w",
                      fg_color=BG, hover_color=PURPLE, command=self.choose_directory).pack(fill="x", padx=8, pady=3)
        self.action_update = ctk.CTkButton(settings, text=tr('Обновить yt-dlp'), image=self.icons["update"],
                                           anchor="w", fg_color=BG, hover_color=PURPLE,
                                           command=lambda: self.start(update_ytdlp, prepare_directory=False))
        self.action_update.pack(fill="x", padx=8, pady=(3, 8))
        self.buttons.append(self.action_update)

        support = ctk.CTkFrame(bottom, fg_color=CARD, corner_radius=12)
        support.pack(fill="x")
        ctk.CTkLabel(support, text=tr('Поддержать автора'), text_color=TEXT,
                     font=ctk.CTkFont(size=12, weight="bold")).pack(anchor="w", padx=10, pady=(6, 2))
        badges = ctk.CTkFrame(support, fg_color="transparent")
        badges.pack(fill="x", padx=7, pady=(1, 8))
        for index, (text, icon, color, hover, url) in enumerate((
            ("Boosty", "boosty", "#F15F2C", "#c34724", "https://boosty.to/skameycka"),
            ("Dalink", "dalink", "#8B5CF6", "#7045d5", "https://dalink.to/skameycka"),
        )):
            badges.grid_columnconfigure(index, weight=1, uniform="badge")
            ctk.CTkButton(badges, text=text, image=self.icons[icon], width=1, height=28,
                          fg_color=color, hover_color=hover, text_color="#ffffff", corner_radius=6,
                          font=ctk.CTkFont(size=12, weight="bold"),
                          command=lambda link=url: webbrowser.open(link)).grid(row=0, column=index, padx=2, sticky="ew")

    def download_panel(self, panel):
        card = self.card(panel)
        self.label(card, tr('Адрес видео или аудио'))
        row = ctk.CTkFrame(card, fg_color="transparent")
        row.pack(fill="x", padx=18, pady=4)
        row.grid_columnconfigure(0, weight=1)
        self.url_value = StringVar(master=self)
        self.url = ctk.CTkEntry(row, textvariable=self.url_value, placeholder_text="https://…", height=38, fg_color=BG)
        self.url.grid(row=0, column=0, sticky="ew")
        ctk.CTkButton(row, text=tr('Вставить'), image=self.icons["paste"], width=106, height=38,
                      fg_color=PURPLE, command=self.paste).grid(row=0, column=1, padx=(8, 6))
        self.clear_link = ctk.CTkButton(row, text="", image=self.icons["clear"], width=40, height=38,
                                       fg_color=BG, hover_color=PURPLE, command=lambda: self.url_value.set(""))
        self.clear_link.grid(row=0, column=2)
        self.clear_link.bind("<Enter>", lambda _: self.clear_link.configure(border_width=1, border_color=BLUE))
        self.clear_link.bind("<Leave>", lambda _: self.clear_link.configure(border_width=0))
        self.label(card, tr('Качество'))
        self.quality = ctk.CTkOptionMenu(card, values=[tr(value) for value in QUALITIES], fg_color=BG, button_color=BLUE)
        self.quality.pack(fill="x", padx=18, pady=(0, 7))
        self.action(card, tr('Скачать'), self.start_download)

        preview = self.card(panel)
        preview.grid_columnconfigure(1, weight=1)
        self.preview_placeholder = ctk.CTkImage(self.preview_art(), size=(152, 86))
        self.preview_image = ctk.CTkLabel(preview, text="", image=self.preview_placeholder)
        self.preview_image.grid(row=0, column=0, rowspan=3, padx=(15, 13), pady=15, sticky="nw")
        ctk.CTkLabel(preview, text=tr('ПРЕДПРОСМОТР'), text_color="#83b6ff", anchor="w",
                     font=ctk.CTkFont(size=10, weight="bold")).grid(row=0, column=1, padx=(0, 12), pady=(12, 0), sticky="ew")
        self.preview_title = ctk.CTkLabel(preview, text=tr('Вставьте ссылку на ролик'), anchor="w", justify="left",
                                          wraplength=255, font=ctk.CTkFont(size=15, weight="bold"))
        self.preview_title.grid(row=1, column=1, sticky="ew", padx=(0, 12))
        self.preview_details = ctk.CTkLabel(preview, text=tr('Здесь появятся название, длительность и площадка'),
                                            text_color=MUTED, anchor="w", justify="left", wraplength=255)
        self.preview_details.grid(row=2, column=1, sticky="ew", padx=(0, 12), pady=(0, 10))
        self.url_value.trace_add("write", self.schedule_preview)

    @staticmethod
    def preview_art():
        image = Image.new("RGBA", (336, 188))
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((0, 0, 335, 187), radius=20, fill="#192741", outline="#38517c", width=2)
        icon = app_art(78)
        image.alpha_composite(icon, (129, 55))
        return image

    def show_preview(self, title, details, image=None):
        self.preview_current = ctk.CTkImage(image, size=(152, 86)) if image is not None else self.preview_placeholder
        self.preview_image.configure(image=self.preview_current)
        self.preview_title.configure(text=title)
        self.preview_details.configure(text=details)

    def schedule_preview(self, *_):
        self.preview_token += 1
        if self.preview_timer is not None:
            self.after_cancel(self.preview_timer)
            self.preview_timer = None
        if self.preview_job is not None:
            self.preview_job.stop()
            self.preview_job = None
        url = self.url_value.get().strip()
        if not valid_url(url):
            self.show_preview(tr('Вставьте ссылку на ролик'), tr('Здесь появятся название, длительность и площадка'))
            return
        self.show_preview(tr('Загружаем сведения…'), tr('Обложка загружается в фоне'))
        self.preview_timer = self.after(500, self.start_preview, self.preview_token, url)

    def start_preview(self, token, url):
        self.preview_timer = None
        job = Job()
        self.preview_job = job

        def worker():
            JOB_STATE.job = job
            try:
                payload = preview_link(url)
                job.check()
            except Cancelled:
                return
            except Exception:
                payload = (tr('Предпросмотр недоступен'), tr('Можно попробовать скачать ролик по этой ссылке.'), None)
            finally:
                JOB_STATE.job = None
            self.events.put(("preview", token, *payload))
        threading.Thread(target=worker, daemon=True).start()

    def file_entry(self, card):
        self.label(card, tr('Исходное видео, аудио, изображение или PDF'))
        files = ctk.CTkFrame(card, fg_color="transparent")
        files.pack(fill="x", padx=16, pady=(0, 5))
        files.grid_columnconfigure((0, 1), weight=1, uniform="file")
        entry = ctk.CTkEntry(files, height=35, fg_color=BG, placeholder_text=tr('Путь к файлу'))
        entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        def drop(paths):
            if len(paths) != 1 or not paths[0].is_file():
                messagebox.showwarning(tr('Файл для сжатия'), tr('Перетащи один существующий файл.'), parent=self)
                return
            entry.delete(0, "end")
            entry.insert(0, str(paths[0]))

        self.compress_drop = DropCard(files, lambda: self.choose_file(entry), drop, self.dnd_ready, height=48)
        self.compress_drop.grid(row=0, column=1, sticky="ew")
        return entry


    def compress_panel(self, panel):
        card = self.card(panel)
        card.pack_configure(pady=2)
        self.compress_file = self.file_entry(card)
        presets = ctk.CTkFrame(card, fg_color="transparent")
        presets.pack(fill="x", padx=12, pady=(0, 2))
        for column in range(2):
            presets.grid_columnconfigure(column, weight=1, uniform="size")
        options = (
            (10, "10 МБ (Discord без Nitro)"),
            (25, "25 МБ (Почта / Gmail)"),
            (50, "50 МБ (Nitro Basic / TG-боты)"),
            (500, "500 МБ (Discord Nitro)"),
            (2000, "2000 МБ / 2 ГБ (Telegram)"),
        )
        preset_font = ctk.CTkFont(size=11)
        for index, (size, label) in enumerate(options):
            button = ctk.CTkButton(presets, text=tr(label), width=1, height=29, fg_color=BLUE,
                                   hover_color="#245fc1", text_color="#091424", font=preset_font,
                                   command=lambda n=size: self.start_compress(n))
            button.grid(row=index // 2, column=index % 2, columnspan=2 if index == 4 else 1,
                        sticky="ew", padx=4, pady=2)
            self.buttons.append(button)
        help_label = ctk.CTkLabel(card, text=tr(
            "Discord: пресеты 10 и 500 МБ с запасом при лимитах до 20 МБ и 1 ГБ."
        ), text_color=MUTED, justify="left", anchor="w", font=ctk.CTkFont(size=11), wraplength=420)
        help_label.pack(fill="x", padx=18, pady=(0, 9))
        help_label.bind("<Configure>", lambda event: help_label.configure(wraplength=max(200, event.width)))
        manual = self.card(panel)
        manual.pack_configure(pady=2)
        ctk.CTkLabel(manual, text=tr('Ручной лимит · для килобайт укажи долю МБ, например 0,25 = 250 КБ'),
                     text_color=MUTED, justify="left").pack(anchor="w", padx=18, pady=(8, 3))
        target = ctk.CTkFrame(manual, fg_color="transparent")
        target.pack(fill="x", padx=18, pady=(0, 3))
        target.grid_columnconfigure((0, 1), weight=1, uniform="target")
        self.compress_limit = ctk.CTkEntry(target, height=32, fg_color=BG,
                                          placeholder_text=tr('Целевой размер или процент'))
        self.compress_limit.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        self.compress_units = ctk.CTkOptionMenu(target, height=32, values=[tr(value) for value in MB_UNITS],
                                                fg_color=BG, button_color=BLUE)
        self.compress_units.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        self.action(manual, tr('Сжать по заданному значению'), self.start_manual_compress)

    def convert_panel(self, panel):
        card = self.card(panel)
        self.label(card, tr('Документ, изображение, аудио или видео'))
        self.convert_paths = ()
        self.convert_options = ()
        self.file_summary = ctk.CTkLabel(card, text=tr('Файл не выбран'), text_color=MUTED,
                                         anchor="w", justify="left", wraplength=480)
        self.file_summary.pack(fill="x", padx=18, pady=5)
        self.convert_drop = DropCard(card, self.choose_conversion, self.set_conversion_paths, self.dnd_ready)
        self.convert_drop.pack(fill="x", padx=18, pady=8)
        self.label(card, tr('Выходной формат или действие'))
        self.format = ctk.CTkOptionMenu(card, values=[tr('Выбери файл')], state="disabled", fg_color=BG,
                                        button_color=BLUE, command=self.update_converter_options)
        self.format.pack(fill="x", padx=18, pady=4)
        self.trim_box = ctk.CTkFrame(card, fg_color="transparent")
        self.begin = self.entry(self.trim_box, tr('Начало (мм:сс)'))
        self.end = self.entry(self.trim_box, tr('Конец (мм:сс)'))
        self.copy = ctk.CTkCheckBox(self.trim_box, text=tr('Без перекодирования · границы по ключевым кадрам'))
        self.copy.pack(anchor="w", padx=18, pady=12)
        self.pages_box = ctk.CTkFrame(card, fg_color="transparent")
        self.pages = self.entry(self.pages_box, tr('Страницы, например 1,3-5'))
        self.action(card, tr('Выполнить конвертацию'), self.start_convert)
        self.convert_action = self.buttons[-1]

    def choose_conversion(self):
        names = filedialog.askopenfilenames(parent=self, title=tr('Выбрать файл или несколько PDF / изображений'))
        if names:
            self.set_conversion_paths(tuple(map(Path, names)))

    def set_conversion_paths(self, paths):
        if not paths or any(not path.is_file() for path in paths):
            messagebox.showwarning(tr('Файлы'), tr('Перетащи существующие файлы.'), parent=self)
            return
        types = {extension(path) for path in paths}
        if len(paths) > 1:
            if types == {"pdf"}:
                options = ("PDF · Объединить",)
            elif types and types <= IMAGE_EXTS:
                options = ("PDF",)
            else:
                messagebox.showwarning(tr('Файлы'), tr('Выбери один файл, несколько PDF или несколько изображений.'), parent=self)
                return
        else:
            suffix = extension(paths[0])
            options = DOC_FORMATS.get(suffix) or (IMAGE_FORMATS if suffix in IMAGE_EXTS else FORMATS)
        self.convert_paths = paths
        self.convert_options = options
        self.convert_media = options == FORMATS
        self.file_summary.configure(text=paths[0].name if len(paths) == 1 else tr('Файлов выбрано: {0}', len(paths)))
        self.format.configure(values=[tr(option) for option in options], state="normal")
        self.format.set(tr(options[0]))
        for entry in (self.begin, self.end, self.pages):
            entry.delete(0, "end")
        self.copy.deselect()
        self.update_converter_options(options[0])

    def update_converter_options(self, fmt):
        self.trim_box.pack_forget()
        self.pages_box.pack_forget()
        if self.convert_media:
            self.trim_box.pack(fill="x", before=self.convert_action)
        elif original_choice(fmt, self.convert_options) == "PDF · Извлечь страницы":
            self.pages_box.pack(fill="x", before=self.convert_action)


    def paste(self):
        try:
            value = self.clipboard_get()
        except TclError:
            messagebox.showwarning(tr('Буфер обмена'), tr('В буфере обмена нет текста.'), parent=self)
            return
        self.url_value.set(value.strip())

    def choose_file(self, entry):
        value = filedialog.askopenfilename(parent=self, title=tr('Выбрать видео или аудио'),
                                          filetypes=[(tr('Поддерживаемые файлы'), "*.mp4 *.mkv *.webm *.mov *.avi *.mp3 *.wav *.ogg *.flac *.m4a *.jpg *.jpeg *.png *.webp *.pdf"), (tr('Все файлы'), "*.*")])
        if value:
            entry.delete(0, "end")
            entry.insert(0, value)

    def choose_directory(self):
        folder = filedialog.askdirectory(parent=self, initialdir=self.directory if self.directory.exists() else Path.home())
        if folder:
            self.directory = Path(folder)
            self.directory_label.configure(text=folder)
            if not self.busy:
                self.status.configure(text=tr('Папка сохранения: {0}', folder))

    def open_folder(self):
        if self.last:
            try:
                os.startfile(str(self.last.parent))
            except OSError as exc:
                messagebox.showerror(tr('Папка недоступна'), str(exc), parent=self)

    def open_file(self):
        if self.last:
            try:
                os.startfile(str(self.last))
            except OSError as exc:
                messagebox.showerror(tr('Файл недоступен'), str(exc), parent=self)

    def input_file(self, entry):
        value = entry.get().strip().strip('"')
        path = Path(value)
        if value and path.is_file():
            return path
        messagebox.showwarning(tr('Исходный файл'), tr('Выбери существующий файл.'), parent=self)
        return None

    def start_download(self):
        url = self.url.get().strip()
        if not valid_url(url):
            messagebox.showwarning(tr('Ссылка'), tr('Вставь корректный HTTP или HTTPS URL.'), parent=self)
            return
        self.start(download, url, original_choice(self.quality.get(), QUALITIES))

    def start_compress(self, size):
        path = self.input_file(self.compress_file)
        if path is not None:
            self.start(compress_asset, path, size * 1_000_000)

    def start_manual_compress(self):
        path = self.input_file(self.compress_file)
        if path is None:
            return
        try:
            value = float(self.compress_limit.get().strip().replace(",", "."))
            limit = target_bytes(path, value, original_choice(self.compress_units.get(), MB_UNITS) == MB_UNITS[1])
        except (ValueError, OverflowError) as exc:
            messagebox.showwarning(tr('Размер файла'), str(exc) if not isinstance(exc, OverflowError)
                                   and "could not convert" not in str(exc) else tr('Укажи корректное число.'), parent=self)
            return
        except OSError as exc:
            messagebox.showerror(tr('Файл недоступен'), str(exc), parent=self)
            return
        self.start(compress_asset, path, limit)

    def start_convert(self):
        paths = self.convert_paths
        if not paths or any(not path.is_file() for path in paths):
            messagebox.showwarning(tr('Исходный файл'), tr('Выбери существующий файл.'), parent=self)
            return
        fmt = original_choice(self.format.get(), self.convert_options)
        if self.convert_media:
            self.start(convert, paths[0], fmt.lower(), self.begin.get(), self.end.get(), bool(self.copy.get()))
        elif extension(paths[0]) in IMAGE_EXTS:
            self.start(convert_image, paths, fmt)
        else:
            self.start(convert_document, paths, fmt, self.pages.get())

    def start(self, operation, *args, prepare_directory=True):
        if self.busy:
            return
        self.busy = True
        job = self.job = Job()
        self.progress.set(0)
        self.status.configure(text=tr('Подготовка…'))
        self.cancel_button.configure(state="normal", text=tr('Отмена'))
        self.cancel_button.grid()
        for button in self.buttons:
            button.configure(state="disabled")
        directory = self.directory

        def report(fraction, text):
            job.check()
            self.events.put(("progress", fraction, text))

        def worker():
            JOB_STATE.job = job
            try:
                if prepare_directory:
                    directory.mkdir(parents=True, exist_ok=True)
                output = operation(*args, directory, report)
                job.check()
                path, mode = output if isinstance(output, tuple) else (output, "")
                self.events.put(("done", path, mode))
            except Cancelled:
                self.events.put(("cancelled",))
            except Exception as exc:
                self.events.put(("cancelled",) if job.stopped else ("error", str(exc)))
            finally:
                JOB_STATE.job = None
        threading.Thread(target=worker, daemon=True).start()

    def cancel(self):
        if self.job is not None and self.job.stop():
            self.cancel_button.configure(state="disabled", text=tr('Отменяем…'))
            self.status.configure(text=tr('Отмена · завершение текущего шага'))

    def drain(self):
        while True:
            try:
                kind, *value = self.events.get_nowait()
            except queue.Empty:
                break
            if kind == "preview":
                if value[0] == self.preview_token:
                    self.show_preview(*value[1:])
                continue
            if kind == "progress":
                if self.job is not None and not self.job.stopped:
                    self.progress.set(value[0])
                    self.status.configure(text=value[1])
                continue
            self.busy = False
            self.job = None
            self.cancel_button.grid_remove()
            for button in self.buttons:
                button.configure(state="normal")
            if kind == "done":
                path, mode = value
                self.progress.set(1)
                if path is None:
                    self.status.configure(text=tr('Готово · {0}', mode))
                    continue
                self.last = path
                details = mode or path.name
                self.status.configure(text=tr('Готово · {0:.2f} МБ · {1}', path.stat().st_size / 1000000, details))
                self.open_button.configure(state="normal")
                self.open_file_button.configure(state="normal")
            elif kind == "cancelled":
                self.progress.set(0)
                self.status.configure(text=tr('Операция отменена'))
            else:
                self.progress.set(0)
                self.status.configure(text=tr('Операция завершилась с ошибкой'))
                messagebox.showerror(APP_NAME, value[0], parent=self)
        self.after(80, self.drain)


    def request_language(self, value):
        global LANGUAGE
        lang = value.lower()
        if self.busy or lang not in ("ru", "en") or lang == LANGUAGE:
            self.language_selector.set(LANGUAGE.upper())
            return
        state = self.snapshot()
        self.preview_token += 1
        if self.preview_timer is not None:
            self.after_cancel(self.preview_timer)
            self.preview_timer = None
        if self.preview_job is not None:
            self.preview_job.stop()
            self.preview_job = None
        LANGUAGE = lang
        save_language(lang)
        self.sidebar.destroy()
        self.body.destroy()
        self.build_interface()
        self.restore(state)

    def snapshot(self):
        return {
            "tab": self.active_tab, "geometry": self.geometry(),
            "directory": self.directory, "last": self.last, "url": self.url_value.get(),
            "quality": original_choice(self.quality.get(), QUALITIES),
            "compress_path": self.compress_file.get(),
            "limit": self.compress_limit.get(),
            "units": original_choice(self.compress_units.get(), MB_UNITS),
            "convert_paths": self.convert_paths,
            "format": original_choice(self.format.get(), self.convert_options),
            "begin": self.begin.get(), "end": self.end.get(), "pages": self.pages.get(),
            "copy": bool(self.copy.get()),
        }

    def restore(self, state):
        self.geometry(state["geometry"])
        self.directory = state["directory"]
        self.directory_label.configure(text=str(self.directory))
        self.last = state["last"]
        if self.last is not None:
            self.open_file_button.configure(state="normal")
            self.open_button.configure(state="normal")
        self.quality.set(tr(state["quality"]))
        self.compress_units.set(tr(state["units"]))
        self.compress_file.insert(0, state["compress_path"])
        self.compress_limit.insert(0, state["limit"])
        paths = state["convert_paths"]
        if paths and all(path.is_file() for path in paths):
            self.set_conversion_paths(paths)
            choice = state["format"]
            if choice in self.convert_options:
                self.format.set(tr(choice))
                self.update_converter_options(choice)
            for widget, key in ((self.begin, "begin"), (self.end, "end"), (self.pages, "pages")):
                widget.insert(0, state[key])
            if state["copy"]:
                self.copy.select()
        self.switch(state["tab"])
        self.url_value.set(state["url"])


    def close(self):
        if self.busy:
            messagebox.showinfo(APP_NAME, tr('Отмени операцию или дождись её завершения.'), parent=self)
            return
        if self.preview_job is not None:
            self.preview_job.stop()
        self.destroy()



if __name__ == "__main__":
    if "--make-icon" in sys.argv:
        make_icon(ROOT / "app.ico")
        raise SystemExit(0)
    ctk.set_appearance_mode("dark")
    LANGUAGE = read_language()
    app = SkameyckaMedia()
    if "--smoke-test" in sys.argv:
        import docx2pdf
        import pythoncom
        from docx import Document
        from pdf2docx import Converter
        from reportlab.platypus import SimpleDocTemplate
        assert app.dnd_ready, "TkDND failed to load"
        assert (ROOT / "app.ico").is_file()
        if "--verify-portable" in sys.argv:
            assert getattr(sys, "frozen", False)
            for name, argument in (("yt-dlp", "--version"), ("ffmpeg", "-version")):
                resolved = Path(tool(name))
                assert resolved.parent == ROOT and resolved.is_file(), resolved
                assert capture([str(resolved), argument], timeout=20).returncode == 0
        if "--verify-languages" in sys.argv:
            app.request_language("EN")
            assert app.nav[2].cget("text") == "Universal Converter"
            app.request_language("RU")
            assert app.nav[2].cget("text") == tr("Универсальный конвертер")
        app.after(500, app.destroy)
    app.mainloop()
