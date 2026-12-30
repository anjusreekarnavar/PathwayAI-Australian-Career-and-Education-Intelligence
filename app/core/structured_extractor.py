from typing import TypeVar

import httpx

from ollama import Client, ResponseError

from pydantic import BaseModel, ValidationError

from app.core.exceptions import (
    LLMConnectionError,
    LLMResponseError,
    ProfileValidationError
)


T = TypeVar("T", bound=BaseModel)


client = Client(
    host="http://localhost:11434",
    timeout=120.0
)
def extract_structured_data(
    text: str,
    schema: type[T],
    system_prompt: str,
    model: str = "qwen2.5:3b"
) -> T:

    if not text.strip():
        raise ValueError("Input text cannot be empty")

    try:

        response = client.chat(
            model=model,

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": (
                        "Extract structured information "
                        "from the following document:\n\n"
                        f"<document>\n{text}\n</document>"
                    )
                }
            ],

            format=schema.model_json_schema(),

            options={
                "temperature": 0
            },

            stream=False
        )

    except (ConnectionError, httpx.ConnectError) as error:

        raise LLMConnectionError(
            "Unable to connect to Ollama"
        ) from error

    except httpx.TimeoutException as error:

        raise LLMConnectionError(
            "Ollama request timed out"
        ) from error

    except ResponseError as error:

        raise LLMResponseError(
            f"Ollama request failed: {error}"
        ) from error

    content = response.message.content

    if not content or not content.strip():

        raise LLMResponseError(
            "Ollama returned an empty response"
        )

    try:

        return schema.model_validate_json(content)

    except ValidationError as error:

        raise ProfileValidationError(
            f"LLM output does not match {schema.__name__}"
        ) from error