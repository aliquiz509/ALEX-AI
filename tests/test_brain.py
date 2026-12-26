
import unittest

from core.brain import AlexBrain


class TestAlexAI(unittest.TestCase):

    def setUp(self):
        self.ai = AlexBrain()

    def test_greeting(self):
        result = self.ai.think("Bonjou")
        self.assertIn(
            result,
            self.ai.responses["greeting"]["ht"]
        )

    def test_identity(self):
        result = self.ai.think("Kijan ou rele?")
        self.assertIn("ALEX AI", result)

    def test_french(self):
        result = self.ai.think("Bonjour")
        self.assertIn(
            result,
            self.ai.responses["greeting"]["fr"]
        )

    def test_english(self):
        result = self.ai.think("Hello")
        self.assertIn(
            result,
            self.ai.responses["greeting"]["en"]
        )

    def test_thanks(self):
        result = self.ai.think("Mèsi")
        self.assertIn(
            result,
            self.ai.responses["thanks"]["ht"]
        )

    def test_unknown(self):
        result = self.ai.think("xyz123")
        self.assertIn("devlopman", result)

    def test_empty(self):
        result = self.ai.think("")
        self.assertIn("Tanpri", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)

