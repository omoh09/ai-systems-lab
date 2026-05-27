from unittest.mock import patch, MagicMock

from app.services.openai_service import generate_doc


@patch("app.services.openai_service.openai.ChatCompletion.create")
def test_generate_doc_returns_content(mock_create):
    mock_response = {
        "choices": [
            {
                "message": {
                    "content": '{"description":"Login endpoint"}'
                }
            }
        ]
    }

    mock_create.return_value = mock_response

    result = generate_doc("Test prompt")

    assert result == '{"description":"Login endpoint"}'


@patch("app.services.openai_service.openai.ChatCompletion.create")
def test_generate_doc_calls_openai(mock_create):
    mock_response = {
        "choices": [
            {
                "message": {
                    "content": "{}"
                }
            }
        ]
    }

    mock_create.return_value = mock_response

    generate_doc("Test prompt")

    mock_create.assert_called_once()


@patch("app.services.openai_service.openai.ChatCompletion.create")
def test_generate_doc_uses_correct_model(mock_create):
    mock_response = {
        "choices": [
            {
                "message": {
                    "content": "{}"
                }
            }
        ]
    }

    mock_create.return_value = mock_response

    generate_doc("Test prompt")

    args, kwargs = mock_create.call_args

    assert kwargs["model"] == "gpt-4o-mini"


@patch("app.services.openai_service.openai.ChatCompletion.create")
def test_generate_doc_sends_prompt(mock_create):
    mock_response = {
        "choices": [
            {
                "message": {
                    "content": "{}"
                }
            }
        ]
    }

    mock_create.return_value = mock_response

    test_prompt = "Generate API docs"

    generate_doc(test_prompt)

    args, kwargs = mock_create.call_args

    messages = kwargs["messages"]

    assert messages[1]["content"] == test_prompt