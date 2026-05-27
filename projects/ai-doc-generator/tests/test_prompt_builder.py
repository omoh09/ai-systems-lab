from app.services.prompt_builder import build_prompt


def test_build_prompt_returns_string():
    endpoint = {
        "method": "POST",
        "path": "/login",
        "summary": "Login user",
        "request_body": {},
        "responses": {}
    }

    prompt = build_prompt(endpoint)

    assert isinstance(prompt, str)


def test_build_prompt_contains_endpoint_details():
    endpoint = {
        "method": "POST",
        "path": "/login",
        "summary": "Login user",
        "request_body": {
            "email": "test@test.com"
        },
        "responses": {
            "200": "Success"
        }
    }

    prompt = build_prompt(endpoint)

    assert "POST" in prompt
    assert "/login" in prompt
    assert "Login user" in prompt


def test_build_prompt_contains_required_output_structure():
    endpoint = {
        "method": "GET",
        "path": "/users",
        "summary": "Get users",
        "request_body": {},
        "responses": {}
    }

    prompt = build_prompt(endpoint)

    assert '"description"' in prompt
    assert '"request_example"' in prompt
    assert '"response_example"' in prompt
    assert '"notes"' in prompt