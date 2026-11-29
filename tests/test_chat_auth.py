import unittest
from unittest.mock import patch

from fastapi import HTTPException

from handlers.chat import ChatRequest, chat


class ChatEndpointAuthenticationTests(unittest.TestCase):
    def test_missing_server_token_fails_closed(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(HTTPException) as raised:
                chat(ChatRequest(prompt="hello"), "Bearer anything")
        self.assertEqual(raised.exception.status_code, 503)

    def test_missing_or_invalid_bearer_token_is_rejected(self):
        with patch.dict("os.environ", {"JARVIS_CHAT_API_TOKEN": "secret"}, clear=True):
            for header in (None, "secret", "Bearer wrong"):
                with self.subTest(header=header):
                    with self.assertRaises(HTTPException) as raised:
                        chat(ChatRequest(prompt="hello"), header)
                    self.assertEqual(raised.exception.status_code, 401)

    def test_valid_bearer_token_reaches_pipeline(self):
        expected = {"status": "success", "reply": "ok"}
        with patch.dict("os.environ", {"JARVIS_CHAT_API_TOKEN": "secret"}, clear=True):
            with patch("handlers.chat.process_message", return_value=expected) as process:
                result = chat(ChatRequest(prompt="hello"), "Bearer secret")
        process.assert_called_once_with("hello")
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
