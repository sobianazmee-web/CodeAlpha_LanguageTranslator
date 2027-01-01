import unittest
from unittest.mock import Mock, patch

import requests

from translator import (
    API_URL,
    MAX_TEXT_LENGTH,
    TranslationError,
    translate_text,
)


class TranslateTextTests(unittest.TestCase):
    @patch("translator.requests.get")
    def test_translates_and_decodes_html_entities(self, get):
        response = Mock()
        response.json.return_value = {
            "responseStatus": 200,
            "responseData": {"translatedText": "Tom &amp; Jerry"},
        }
        get.return_value = response

        result = translate_text("Hello", "en", "fr")

        self.assertEqual(result, "Tom & Jerry")
        get.assert_called_once_with(
            API_URL,
            params={"q": "Hello", "langpair": "en|fr"},
            timeout=20,
        )
        response.raise_for_status.assert_called_once()

    @patch("translator.requests.get")
    def test_rejects_text_over_service_limit_without_request(self, get):
        with self.assertRaises(ValueError):
            translate_text("a" * (MAX_TEXT_LENGTH + 1), "en", "fr")

        get.assert_not_called()

    @patch("translator.requests.get")
    def test_rejects_unexpected_response_shape(self, get):
        response = Mock()
        response.json.return_value = {"responseStatus": 200}
        get.return_value = response

        with self.assertRaises(TranslationError):
            translate_text("Hello", "en", "fr")

    @patch("translator.requests.get")
    def test_propagates_request_errors(self, get):
        get.side_effect = requests.exceptions.Timeout

        with self.assertRaises(requests.exceptions.Timeout):
            translate_text("Hello", "en", "fr")


if __name__ == "__main__":
    unittest.main()
