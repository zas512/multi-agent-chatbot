import os
import shutil
from fastapi import UploadFile
from pathlib import Path

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"


def save_uploaded_files(files: list[UploadFile]) -> list[str]:
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_paths = []
    for file in files:
        if not file.filename:
            raise ValueError("Uploaded file must have a filename")
        safe_filename = Path(file.filename).name
        path = UPLOAD_DIR / safe_filename
        with open(path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        file_paths.append(str(path))
    return file_paths
