import unittest
from unittest.mock import Mock, patch

from ai_risk import call_purdue_genai, requires_review_hold, validate_model_output


class AiRiskTests(unittest.TestCase):
    def test_valid_output_needs_confirmation_for_hold(self):
        raw = '{"label":"margin","severity":"high","evidence":"Margins declined.","source_citation":"Tesla filing p. 1"}'
        extraction = validate_model_output(raw, "Tesla filing p. 1")
        self.assertFalse(requires_review_hold(extraction, False))
        self.assertTrue(requires_review_hold(extraction, True))

    def test_malformed_output_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_model_output("not json", "Tesla filing p. 1")

    def test_citation_whitespace_is_normalized(self):
        raw = '{"label":"margin","severity":"medium","evidence":"Margins declined.","source_citation":"Tesla filing   p. 1"}'
        extraction = validate_model_output(raw, " Tesla filing p. 1 ")
        self.assertEqual(extraction.label, "margin")

    def test_citation_punctuation_is_normalized(self):
        raw = '{"label":"margin","severity":"medium","evidence":"Margins declined.","source_citation":"Tesla, filing—p. 1"}'
        extraction = validate_model_output(raw, "Tesla filing p 1")
        self.assertEqual(extraction.severity, "medium")

    @patch.dict("os.environ", {}, clear=True)
    def test_api_call_requires_local_key(self):
        with self.assertRaises(ValueError):
            call_purdue_genai("excerpt", "Tesla filing p. 1")

    @patch("ai_risk.requests.post")
    @patch.dict("os.environ", {"GENAI_API_KEY": "local-test-key"}, clear=True)
    def test_api_call_extracts_returned_text(self, post):
        response = Mock()
        response.json.return_value = {"choices": [{"message": {"content": "{}"}}]}
        post.return_value = response
        self.assertEqual(call_purdue_genai("excerpt", "Tesla filing p. 1"), "{}")
        response.raise_for_status.assert_called_once()


if __name__ == "__main__":
    unittest.main()
