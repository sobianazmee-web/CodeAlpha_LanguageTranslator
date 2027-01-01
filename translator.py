import html

import requests

API_URL = "https://api.mymemory.translated.net/get"
MAX_TEXT_LENGTH = 500
REQUEST_TIMEOUT_SECONDS = 20


class TranslationError(Exception):
    """Raised when the translation service returns an unusable response."""


def translate_text(text: str, source_language: str, target_language: str) -> str:
    if not text.strip():
        raise ValueError("Text must not be empty.")
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(
            f"Text must not exceed {MAX_TEXT_LENGTH} characters."
        )
    if source_language == target_language:
        raise ValueError("Source and target languages must be different.")

    response = requests.get(
        API_URL,
        params={
            "q": text,
            "langpair": f"{source_language}|{target_language}",
        },
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()

    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError as error:
        raise TranslationError(
            "The translation service returned an invalid response."
        ) from error

    if not isinstance(data, dict) or data.get("responseStatus") != 200:
        raise TranslationError(
            "Translation service could not complete your request. "
            "Please try again later."
        )

    response_data = data.get("responseData")
    if not isinstance(response_data, dict):
        raise TranslationError(
            "The translation service returned an invalid response."
        )

    translated_text = response_data.get("translatedText")
    if not isinstance(translated_text, str):
        raise TranslationError(
            "The translation service returned an invalid response."
        )

    return html.unescape(translated_text)
