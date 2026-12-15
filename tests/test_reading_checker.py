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

    def test_proper_nouns_are_filtered_from_long_words(self):
        result = analyze(
            "On most maps, Greenland looks huge, but its real direction "
            "and size are different. Greenland is smaller than Africa."
        )
        self.assertNotIn("greenland", result["long_words"])
        self.assertIn("direction", result["long_words"])
        frequent = [item["word"] for item in result["frequent_words"]]
        self.assertNotIn("greenland", frequent)

    def test_sentence_initial_capital_is_not_a_proper_noun(self):
        result = analyze("Direction matters when you read a map carefully.")
        self.assertIn("direction", result["long_words"])

    def test_word_seen_in_lowercase_is_not_a_proper_noun(self):
        result = analyze(
            "We saw a Highlight reel, and the highlight was wonderful."
        )
        self.assertIn("highlight", result["long_words"])

    def test_syllables(self):
        self.assertEqual(count_syllables("cat"), 1)
        self.assertEqual(count_syllables("banana"), 3)


if __name__ == "__main__":
    unittest.main()
