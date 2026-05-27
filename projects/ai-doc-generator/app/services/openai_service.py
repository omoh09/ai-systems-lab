from openai import OpenAI, RateLimitError
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MOCK_AI = os.getenv("MOCK_AI", "false").lower() == "true"

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing")

    return OpenAI(api_key=api_key)


def generate_doc(prompt: str):
    client = get_client()

    if MOCK_AI:
        return """
        {
            "description": "Mock endpoint description",
            "request_example": {
                "email": "test@test.com",
                "password": "123456"
            },
            "response_example": {
                "token": "jwt-token"
            },
            "notes": "Mock AI response"
        }
        """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You generate structured API documentation."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content

    except RateLimitError:
        return """
        {
            "description": "Quota exceeded",
            "request_example": {},
            "response_example": {},
            "notes": "OpenAI quota exceeded."
        }
        """