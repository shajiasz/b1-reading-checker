import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from reading_checker import analyze, count_syllables


class TestReadingChecker(unittest.TestCase):
    def test_counts_words_and_sentences(self):
        result = analyze("The cat sat. The dog ran fast.")
        self.assertEqual(result["words"], 7)
        self.assertEqual(result["sentences"], 2)

    def test_easy_text_scores_higher_than_hard_text(self):
        easy = analyze("I like cats. Cats are small. They sleep all day.")
        hard = analyze(
            "The institutionalisation of interdisciplinary communication "
            "necessitates considerable organisational restructuring."
        )
        self.assertGreater(
            easy["flesch_reading_ease"], hard["flesch_reading_ease"]
        )

    def test_empty_text_raises(self):
        with self.assertRaises(ValueError):
            analyze("12345 !!!")

    def test_syllables(self):
        self.assertEqual(count_syllables("cat"), 1)
        self.assertEqual(count_syllables("banana"), 3)


if __name__ == "__main__":
    unittest.main()
