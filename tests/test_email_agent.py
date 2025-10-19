import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestEmailAgent(unittest.TestCase):
    def test_imports(self):
        import email_agent
        self.assertTrue(hasattr(email_agent, 'load_inbox'))
        self.assertTrue(hasattr(email_agent, 'process_email'))

if __name__ == '__main__':
    unittest.main()
