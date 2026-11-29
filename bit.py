import shutil
from pathlib import Path

TARGET_DIR = Path.home() / "Downloads"

CATEGORIES = {
    "Изображения": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Документы": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"},
    "Архивы": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Установщики": {".exe", ".msi", ".dmg", ".deb"},
    "Медиа": {".mp3", ".wav", ".mp4", ".mkv", ".avi"},
}

def organize_folder(directory: Path) -> None:
    if not directory.exists():
        print(f"Папка {directory} не найдена.")
        return

    moved_count = 0
    for item in directory.iterdir():
        if item.is_file() and not item.name.startswith("."):
            ext = item.suffix.lower()
            folder_name = next(
                (cat for cat, exts in CATEGORIES.items() if ext in exts), "Разное"
            )
            dest_folder = directory / folder_name
            dest_folder.mkdir(exist_ok=True)
        
            dest_path = dest_folder / item.name
            if not dest_path.exists():
                shutil.move(str(item), str(dest_path))
                moved_count += 1

    print(f"Готово! Перемещено файлов: {moved_count}")


organize_folder(TARGET_DIR)