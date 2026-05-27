from app.services.swagger_parser import extract_endpoints


def test_extract_endpoints_returns_list():
    swagger = {
        "paths": {
            "/login": {
                "post": {
                    "summary": "Login user",
                    "requestBody": {
                        "content": {
                            "application/json": {
                                "example": {
                                    "email": "test@test.com",
                                    "password": "123456"
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Success"
                        }
                    }
                }
            }
        }
    }

    endpoints = extract_endpoints(swagger)

    assert isinstance(endpoints, list)
    assert len(endpoints) == 1


def test_extract_endpoints_contains_correct_values():
    swagger = {
        "paths": {
            "/login": {
                "post": {
                    "summary": "Login user",
                    "requestBody": {},
                    "responses": {}
                }
            }
        }
    }

    endpoints = extract_endpoints(swagger)

    endpoint = endpoints[0]

    assert endpoint["path"] == "/login"
    assert endpoint["method"] == "POST"
    assert endpoint["summary"] == "Login user"


def test_extract_endpoints_handles_empty_paths():
    swagger = {
        "paths": {}
    }

    endpoints = extract_endpoints(swagger)

    assert endpoints == []


def test_extract_endpoints_handles_missing_paths():
    swagger = {}

    endpoints = extract_endpoints(swagger)

    assert endpoints == []