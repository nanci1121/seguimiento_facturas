import os
from typing import List
from ..config.settings import get_settings

settings = get_settings()

def validate_file_extension(filename: str) -> bool:
    ext = filename.split(".")[-1].lower() if "." in filename else ""
    allowed = settings.ALLOWED_EXTENSIONS.split(",")
    return ext in allowed

def validate_file_size(file_size: int) -> bool:
    return file_size <= settings.MAX_UPLOAD_SIZE

def get_safe_filename(filename: str) -> str:
    # Basic sanitization
    from python_slugify import slugify
    base, ext = os.path.splitext(filename)
    return f"{slugify(base)}{ext}"
