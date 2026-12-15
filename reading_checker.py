#!/usr/bin/env python3
"""Estimate how difficult an English text is for a B1 learner.

No third-party dependencies. Usage:
    python3 reading_checker.py article.txt
    python3 reading_checker.py article.txt --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for",
    "from", "has", "have", "he", "her", "his", "i", "in", "is", "it",
    "its", "of", "on", "or", "she", "that", "the", "their", "they",
    "this", "to", "was", "we", "were", "will", "with", "you", "your",
}

WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
SENTENCE_RE = re.compile(r"[^.!?]+[.!?]")


def count_syllables(word: str) -> int:
    """Rough syllable count, good enough for a readability estimate."""
    word = word.lower().strip("'")
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and count > 1:
        count -= 1
    return max(count, 1)


def proper_nouns(text: str) -> set[str]:
    """Detect likely proper nouns (e.g. Greenland, Shakespeare).

    A word counts as a proper noun when it appears capitalised in the
    middle of a sentence and never appears in lowercase. Capitalised
    words at the start of a sentence are ignored, because every word
    is capitalised there.
    """
    capitalised: set[str] = set()
    lowercase: set[str] = set()
    for match in WORD_RE.finditer(text):
        word = match.group()
        if word.islower():
            lowercase.add(word.lower())
            continue
        if not word[0].isupper():
            continue
        # Is this the first word of a sentence? Look back past spaces
        # and quotes: start of text or . ! ? means sentence-initial.
        before = text[: match.start()].rstrip(" \t\r\n\"'“”‘’()")
        if before and before[-1] not in ".!?":
            capitalised.add(word.lower())
    return capitalised - lowercase


def analyze(text: str) -> dict:
    words = [w.lower() for w in WORD_RE.findall(text)]
    sentences = [s.strip() for s in SENTENCE_RE.findall(text) if s.strip()]
    if not words:
        raise ValueError("No English words found in the text.")
    if not sentences:
        sentences = [text.strip()]

    syllables = sum(count_syllables(w) for w in words)
    avg_sentence_length = len(words) / len(sentences)
    avg_syllables = syllables / len(words)
    # Flesch Reading Ease: higher is easier (90+ very easy, below 30 very hard).
    flesch = 206.835 - 1.015 * avg_sentence_length - 84.6 * avg_syllables

    names = proper_nouns(text)
    long_words = sorted({w for w in words if len(w) >= 9 and w not in names})
    frequent = [
        {"word": word, "count": count}
        for word, count in Counter(words).most_common()
        if word not in STOPWORDS and word not in names
    ][:10]

    if flesch >= 70:
        level = "Easy (around A2-B1)"
    elif flesch >= 50:
        level = "Moderate (around B1-B2)"
    elif flesch >= 30:
        level = "Hard (around B2-C1)"
    else:
        level = "Very hard (around C1+)"

    return {
        "words": len(words),
        "sentences": len(sentences),
        "average_sentence_length": round(avg_sentence_length, 1),
        "flesch_reading_ease": round(flesch, 1),
        "estimated_level": level,
        "long_words": long_words,
        "frequent_words": frequent,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="Path to a plain-text English article")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)

    try:
        text = Path(args.file).read_text(encoding="utf-8")
        result = analyze(text)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"Words: {result['words']}")
    print(f"Sentences: {result['sentences']}")
    print(f"Average sentence length: {result['average_sentence_length']} words")
    print(f"Flesch Reading Ease: {result['flesch_reading_ease']}")
    print(f"Estimated level: {result['estimated_level']}")
    if result["long_words"]:
        print("Long words to check: " + ", ".join(result["long_words"]))
    if result["frequent_words"]:
        top = ", ".join(f"{i['word']} ({i['count']})" for i in result["frequent_words"])
        print(f"Frequent words: {top}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
