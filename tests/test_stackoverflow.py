import unittest
from unittest.mock import patch
from stack_sleuth.stackoverflow import fetch_top_answer

class TestStackOverflow(unittest.TestCase):
    @patch('stack_sleuth.stackoverflow.requests.get')
    def test_fetch_top_answer_empty(self, mock_get):
        mock_get.return_value.json.return_value = {"items": []}
        solution = fetch_top_answer("some error")
        self.assertIsNone(solution)

if __name__ == '__main__':
    unittest.main()
