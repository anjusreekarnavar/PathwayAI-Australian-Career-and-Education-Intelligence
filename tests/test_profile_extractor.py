import json
import pytest
import httpx

from unittest.mock import Mock, patch

from ollama import ResponseError

from app.schemas.student import StudentProfile

from app.ingestion.profile_extractor import (
    extract_student_profile,
    extract_profile_from_file
)

from app.core.exceptions import (
    LLMConnectionError,
    LLMResponseError,
    ProfileValidationError
)
def test_successful_extraction():

    mock_response = Mock()

    mock_response.message.content = json.dumps({
        "full_name": "Alex Taylor",
        "skills": [
            {"name": "Python"},
            {"name": "SQL"}
        ]
    })

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        profile = extract_student_profile(
            "Alex Taylor knows Python and SQL."
        )

        assert isinstance(profile, StudentProfile)

        assert profile.full_name == "Alex Taylor"

        assert len(profile.skills) == 2

        assert profile.skills[0].name == "Python"

        mock_chat.assert_called_once()
def test_llm_request_arguments():

    mock_response = Mock()

    mock_response.message.content = "{}"

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        extract_student_profile(
            cv_text="Alex Taylor knows Python.",
            model="qwen2.5:3b"
        )

        arguments = mock_chat.call_args.kwargs

        assert arguments["model"] == "qwen2.5:3b"

        assert arguments["format"] == (
            StudentProfile.model_json_schema()
        )

        assert arguments["options"]["temperature"] == 0

        assert arguments["stream"] is False
def test_invalid_json_response():

    mock_response = Mock()

    mock_response.message.content = (
        "Here is the student information."
    )

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        with pytest.raises(ProfileValidationError):

            extract_student_profile(
                "Alex Taylor knows Python."
            )

def test_invalid_schema_response():

    mock_response = Mock()

    mock_response.message.content = json.dumps({
        "full_name": "Alex Taylor",
        "skills": "Python"
    })

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        with pytest.raises(ProfileValidationError):

            extract_student_profile(
                "Alex Taylor knows Python."
            )
def test_ollama_connection_failure():

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.side_effect = ConnectionError(
            "Server unavailable"
        )

        with pytest.raises(LLMConnectionError):

            extract_student_profile(
                "Alex Taylor knows Python."
            )
def test_ollama_timeout():

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.side_effect = httpx.ReadTimeout(
            "Request timed out"
        )

        with pytest.raises(
            LLMConnectionError,
            match="timed out"
        ):

            extract_student_profile(
                "Alex Taylor knows Python."
            )
def test_model_unavailable():

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.side_effect = ResponseError(
            "Model not found",
            status_code=404
        )

        with pytest.raises(LLMResponseError):

            extract_student_profile(
                cv_text="Alex Taylor knows Python.",
                model="invalid-model"
            )
def test_empty_llm_response():

    mock_response = Mock()

    mock_response.message.content = ""

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        with pytest.raises(
            LLMResponseError,
            match="empty response"
        ):

            extract_student_profile(
                "Alex Taylor knows Python."
            )
def test_empty_cv():

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        with pytest.raises(ValueError):

            extract_student_profile("")

        mock_chat.assert_not_called()
def test_extract_profile_from_file(tmp_path):

    file_path = tmp_path / "student.txt"

    file_path.write_text(
        "Alex Taylor knows Python.",
        encoding="utf-8"
    )

    mock_response = Mock()

    mock_response.message.content = json.dumps({
        "full_name": "Alex Taylor",
        "skills": [
            {"name": "Python"}
        ]
    })

    with patch(
        "app.ingestion.profile_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        profile = extract_profile_from_file(
            file_path
        )

        assert profile.full_name == "Alex Taylor"

        assert profile.skills[0].name == "Python"

        arguments = mock_chat.call_args.kwargs

        assert "Alex Taylor knows Python." in (
            arguments["messages"][1]["content"]
        )