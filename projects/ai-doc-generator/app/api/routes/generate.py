from fastapi import APIRouter
from app.storage.file_store import save_upload, save_mdx
from app.services.swagger_parser import extract_endpoints
from app.services.prompt_builder import build_prompt
from app.services.openai_service import generate_doc, get_client
from app.services.mdx_generator import convert_to_mdx
import json

router = APIRouter()

@router.post("/generate-docs/{file_id}")
def generate_docs(file_id: str):
    with open(f"data/uploads/{file_id}.json") as f:
        swagger = json.load(f)

    endpoints = extract_endpoints(swagger)

    all_mdx = []

    for ep in endpoints:
        prompt = build_prompt(ep)
        ai_response = generate_doc(prompt)

        ai_json = json.loads(ai_response)

        mdx = convert_to_mdx(ep, ai_json)
        all_mdx.append(mdx)

    final_output = "\n\n---\n\n".join(all_mdx)

    path = save_mdx(file_id, final_output)

    return {
        "message": "Docs generated successfully",
        "file": path
    }

@router.post("/test-openai")
def test_openai():
    client = get_client()
    return {"message": "OpenAI client initialized successfully", "client": str(client)}