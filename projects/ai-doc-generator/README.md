# 📘 AI Systems Lab

## 🧠 Project 1 — AI API Documentation Generator

An AI-powered system that converts Swagger/OpenAPI JSON files into clean, human-readable API documentation (MDX format) using Large Language Models.

This is the first project in **AI Systems Lab**, a hands-on engineering lab focused on building real-world AI systems from scratch.

---

# 🚀 Overview

APIs are usually well-defined for machines but not always easy for humans to understand.

This project solves that by automatically transforming:

> Swagger/OpenAPI specs → Developer-friendly documentation

using AI.

---

# ✨ Features

## 📥 Input
- Swagger/OpenAPI JSON file upload

## 🤖 AI Processing
- Endpoint interpretation using LLMs (OpenAI)
- Automatic generation of:
  - Endpoint descriptions
  - Request examples
  - Response examples
  - Basic usage notes

## 📄 Output
- MDX documentation files
- Clean API explanations per endpoint
- Structured developer-friendly format

## ⚙️ System Features
- FastAPI backend service
- Modular architecture
- File-based storage (MVP stage)
- Per-endpoint AI processing pipeline

---

# 🏗️ Architecture

```text
Swagger JSON
    ↓
FastAPI Upload Service
    ↓
Swagger Parser
    ↓
Prompt Builder
    ↓
OpenAI API
    ↓
Structured AI Output
    ↓
MDX Generator
    ↓
File Storage
    ↓
Docs API
```

# Tech Stack
**Backend**
- Python
- FastAPI
- Pydantic
- Uvicorn

**AI Layer**
OpenAI API (GPT models)

**Storage (MVP)**
- Local filesystem (JSON + MDX files)

**Future Enhancements**
- PostgreSQL / MongoDB
- Redis caching
- S3 storage

# Project Structure
```
app/
├── api/
│   └── routes/
│       ├── upload.py
│       ├── generate.py
│       └── docs.py
│
├── core/
│   ├── config.py
│   └── logger.py
│
├── schemas/
│   ├── swagger.py
│   └── ai.py
│
├── services/
│   ├── swagger_parser.py
│   ├── prompt_builder.py
│   ├── openai_service.py
│   └── mdx_generator.py
│
├── storage/
│   └── file_store.py
│
├── utils/
│   ├── json_utils.py
│   └── text_utils.py
│
data/
├── uploads/
└── outputs/
```

# How it work
**How It Works**
1. Upload Swagger File

A Swagger/OpenAPI JSON file is uploaded via API.

2. Parse Endpoints

The system extracts:

- Paths
- HTTP methods
- Request schemas
- Response schemas

3. AI Processing

Each endpoint is passed into a structured AI prompt.

4. Documentation Generation

The AI returns structured JSON output which is converted into MDX.

5. Storage

Final documentation is saved locally as .mdx files.

Getting Started
1. Clone the repository
git clone https://github.com/your-username/ai-systems-lab.git
cd ai-systems-lab/projects/ai-doc-generator
2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
3. Install dependencies
pip install -r requirements.txt
4. Setup environment variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here
5. Run the server
uvicorn app.main:app --reload

6. Open API docs
http://127.0.0.1:8000/docs

# How to Use
Step 1 — Upload Swagger file
POST /api/upload-swagger
Step 2 — Generate documentation
POST /api/generate-docs/{file_id}
Step 3 — Retrieve docs
GET /api/docs/{file_id}

# Roadmap
Phase 1 — MVP (Current)
Swagger upload
AI documentation generation
MDX output

Phase 2
Frontend dashboard (React / Next.js)
Live documentation preview
Downloadable docs bundle

Phase 3
Database integration
Multi-project support
Authentication system

Phase 4 — 
SaaS Evolution
Team collaboration
API version diffing
Postman collection generator
Developer portal hosting

# Learning Outcomes

This project teaches:

AI prompt engineering
LLM-based system design
Backend architecture with FastAPI
Data transformation pipelines
Real-world API tooling design

# Author

Built as part of AI Systems Lab
A personal engineering lab focused on building real AI systems from scratch.

⭐ Support

If this project helps you or inspires you, consider starring the repository.