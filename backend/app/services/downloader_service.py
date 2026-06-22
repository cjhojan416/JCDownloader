import yt_dlp
from pathlib import Path
import re
import os

TEMP_DIR = Path("app/temp")
TEMP_DIR.mkdir(exist_ok=True)


def clean_filename(name: str) -> str:
    """
    Limpia caracteres inválidos para nombres de archivo en Windows.
    """

    name = re.sub(r'[<>:"/\\|?*]', '', name)
    name = re.sub(r'\s+', ' ', name).strip()

    return name


def download_media(url: str, format: str) -> str:
    """
    Descarga un video o audio con yt-dlp y retorna la ruta del archivo final.
    """

    output_template = str(TEMP_DIR / "%(title)s [%(id)s].%(ext)s")

    ydl_opts = {
        "noplaylist": True,
        "quiet": True,
        "outtmpl": output_template,
    }

    # -----------------------
    # MP3
    # -----------------------
    if format == "mp3":
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        })

    # -----------------------
    # MP4
    # -----------------------
    else:
        ydl_opts.update({
            "format": "best[ext=mp4]/best",
        })

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = ydl.prepare_filename(info)

        # corregir extensión si es mp3
        if format == "mp3":
            file_path = str(Path(file_path).with_suffix(".mp3"))

        return file_path


def clean_temp_file(file_path: str):
    """
    Elimina el archivo temporal después de enviarlo al usuario.
    """

    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
            print(f"🧹 Archivo eliminado: {file_path}")
    except Exception as e:
        print(f"❌ Error eliminando archivo: {e}")