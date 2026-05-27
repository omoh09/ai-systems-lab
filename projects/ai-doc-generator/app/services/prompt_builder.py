def build_prompt(endpoint: dict):
    return f"""
You are a senior API documentation expert.

Convert this API into clear documentation.

METHOD: {endpoint['method']}
URL: {endpoint['path']}
SUMMARY: {endpoint.get('summary')}

REQUEST BODY:
{endpoint.get('request_body')}

RESPONSES:
{endpoint.get('responses')}

Return JSON ONLY:
{{
  "description": "",
  "request_example": {{}},
  "response_example": {{}},
  "notes": ""
}}
"""