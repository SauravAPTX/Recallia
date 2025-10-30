from pathlib import Path 
import uuid
import shutil
from pathlib import Path
from typing import List
from fastapi import UploadFile
import os

def upload_image_logic(files, ):
        """Save it on recents"""
        save_dir = Path("photos//recent")
        save_dir.mkdir(exist_ok=True)

        uploaded_files = []

        for file in files:
            ext = os.path.splitext(file.filename)[1]
            unique_name = f"{uuid.uuid4()}{ext}"
            file_path = save_dir / unique_name

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            uploaded_files.append(unique_name)
        return uploaded_files