import json

from unittest.mock import Mock, patch

from app.schemas.job import JobProfile

from app.ingestion.job_extractor import (
    extract_job_profile
)


def test_job_extraction():

    mock_response = Mock()

    mock_response.message.content = json.dumps({
        "job_title": "Machine Learning Engineer",
        "skills": [
            {
                "name": "Python",
                "requirement_level": "required"
            },
            {
                "name": "Kubernetes",
                "requirement_level": "desirable"
            }
        ]
    })

    with patch(
        "app.core.structured_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        job = extract_job_profile(
            "Python is required. Kubernetes is desirable."
        )

        assert isinstance(job, JobProfile)

        assert len(job.skills) == 2

        assert job.skills[0].requirement_level == "required"

        assert job.skills[1].requirement_level == "desirable"

        mock_chat.assert_called_once()


def test_job_extraction_schema():

    mock_response = Mock()

    mock_response.message.content = "{}"

    with patch(
        "app.core.structured_extractor.client.chat"
    ) as mock_chat:

        mock_chat.return_value = mock_response

        extract_job_profile("Software Engineer")

        kwargs = mock_chat.call_args.kwargs

        assert kwargs["format"] == JobProfile.model_json_schema()

        assert kwargs["model"] == "qwen2.5:3b"

        assert kwargs["options"]["temperature"] == 0