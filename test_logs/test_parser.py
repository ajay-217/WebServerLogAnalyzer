import unittest
from analyzer.parser import parse_log_line

class TestLogParser(unittest.TestCase):

    def test_valid_log(self):
        line = '127.0.0.1 - - [10/Oct/2023] "GET /home HTTP/1.1" 200 123'
        result = parse_log_line(line)
        self.assertEqual(result["status"], 200)

    def test_invalid_log(self):
        line = "INVALID LOG"
        result = parse_log_line(line)
        self.assertTrue("ValueError" in result)

if __name__ == "__main__":
    unittest.main()
