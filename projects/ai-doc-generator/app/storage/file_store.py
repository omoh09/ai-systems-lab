import uuid
import json
import os

UPLOAD_DIR = "data/uploads"
OUTPUT_DIR = "data/outputs"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_upload(swagger: dict):
    file_id = str(uuid.uuid4())
    path = f"{UPLOAD_DIR}/{file_id}.json"

    with open(path, "w") as f:
        json.dump(swagger, f)

    return file_id


def save_mdx(file_id: str, content: str):
    path = f"{OUTPUT_DIR}/{file_id}.mdx"

    with open(path, "w") as f:
        f.write(content)

    return path