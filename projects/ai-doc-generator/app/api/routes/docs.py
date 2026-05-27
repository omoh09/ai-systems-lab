from fastapi import APIRouter

router = APIRouter()

@router.get("/docs/{file_id}")
def get_docs(file_id: str):
    path = f"data/outputs/{file_id}.mdx"

    with open(path) as f:
        content = f.read()

    return {
        "file_id": file_id,
        "content": content
    }