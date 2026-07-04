"""
Simple heuristic 'Health Literacy Score' for Arabic medical text.

This is NOT a validated clinical readability formula (Arabic doesn't have a
widely-adopted equivalent of Flesch-Kincaid). Instead it's a transparent,
explainable heuristic combining:
  - average sentence length (in words)
  - average word length (in characters)
  - density of known "difficult" medical terms (from the glossary)

Score is 0-100, where LOWER = easier to read, HIGHER = harder to read.
This gives a simple before/after comparison to show in the UI.
"""

import re
from term_glossary import MEDICAL_GLOSSARY

ARABIC_SENTENCE_SPLIT = re.compile(r"[.!؟\n]+")
ARABIC_WORD_SPLIT = re.compile(r"\s+")


def _split_sentences(text: str):
    parts = [s.strip() for s in ARABIC_SENTENCE_SPLIT.split(text) if s.strip()]
    return parts if parts else [text.strip()]


def _split_words(text: str):
    return [w for w in ARABIC_WORD_SPLIT.split(text) if w]


def complexity_score(text: str) -> int:
    text = text.strip()
    if not text:
        return 0

    sentences = _split_sentences(text)
    words = _split_words(text)

    if not words:
        return 0

    avg_sentence_len = len(words) / len(sentences)
    avg_word_len = sum(len(w) for w in words) / len(words)

    difficult_term_hits = sum(1 for term in MEDICAL_GLOSSARY if term in text)
    difficult_density = difficult_term_hits / max(len(sentences), 1)

    # Weighted heuristic, clamped to 0-100
    raw_score = (
        (avg_sentence_len * 2.2)
        + (avg_word_len * 4.5)
        + (difficult_density * 15)
    )
    return max(0, min(100, round(raw_score)))


def score_label(score: int) -> str:
    if score < 30:
        return "سهل"
    if score < 55:
        return "متوسط"
    if score < 75:
        return "صعب"
    return "صعب جدًا"
