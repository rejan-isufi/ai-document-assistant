from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

class SmokeTest(unittest.TestCase):
    def test_initial_screen_without_ollama(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=60).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.title[0].value, "Local AI document assistant")

if __name__ == "__main__":
    unittest.main()
