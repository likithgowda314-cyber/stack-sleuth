import unittest
from stack_sleuth.runner import extract_error_query

class TestRunner(unittest.TestCase):
    def test_extract_error_query_python_traceback(self):
        stderr = 'Traceback (most recent call last):\n  File "main.py", line 2, in <module>\nIndexError: list index out of range\n'
        query = extract_error_query(stderr)
        self.assertEqual(query, "IndexError: list index out of range")
        
    def test_extract_error_query_with_quotes(self):
        stderr = "ModuleNotFoundError: No module named 'pathspec'"
        query = extract_error_query(stderr)
        self.assertEqual(query, "ModuleNotFoundError: No module named")
        
    def test_empty_stderr(self):
        self.assertEqual(extract_error_query(""), "")

if __name__ == '__main__':
    unittest.main()
