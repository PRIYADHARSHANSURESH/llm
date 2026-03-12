"""
NLP Summarization Engine
Extractive summarization using word frequency scoring (NLTK-based).
"""

import re
import heapq
from collections import defaultdict

# ── Lazy NLTK bootstrap ──────────────────────────────────────────────────────
import nltk

def _ensure_nltk():
    for pkg, path in [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords"),
    ]:
        try:
            nltk.data.find(pkg)
        except LookupError:
            nltk.download(path, quiet=True)

_ensure_nltk()

from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

STOPWORDS = set(stopwords.words("english"))


# ── Text cleaning ────────────────────────────────────────────────────────────

def clean_text(text: str) -> str:
    """Remove HTML tags, extra whitespace, normalize."""
    text = re.sub(r"<[^>]+>", " ", text)           # strip HTML
    text = re.sub(r"\s+", " ", text)                # collapse whitespace
    text = re.sub(r"\[.*?\]", "", text)             # remove [refs]
    return text.strip()


def tokenize_words(sentence: str) -> list[str]:
    """Lowercase word tokens, alpha only, no stopwords."""
    tokens = word_tokenize(sentence.lower())
    return [w for w in tokens if w.isalpha() and w not in STOPWORDS]


# ── Core algorithm ───────────────────────────────────────────────────────────

def build_frequency_table(sentences: list[str]) -> dict[str, float]:
    """
    Compute normalized word frequencies across all sentences.
    """
    freq: dict[str, int] = defaultdict(int)
    for sent in sentences:
        for word in tokenize_words(sent):
            freq[word] += 1

    if not freq:
        return {}

    max_freq = max(freq.values())
    return {word: count / max_freq for word, count in freq.items()}


def score_sentences(sentences: list[str], freq_table: dict[str, float]) -> dict[int, float]:
    """
    Score each sentence by the sum of its word frequencies,
    normalized by sentence length to avoid bias toward long sentences.
    """
    scores: dict[int, float] = {}
    for idx, sent in enumerate(sentences):
        words = tokenize_words(sent)
        if not words:
            continue
        score = sum(freq_table.get(w, 0) for w in words)
        scores[idx] = score / len(words)   # length-normalized
    return scores


def extractive_summary(text: str, num_sentences: int = 3):
    """
    Main entry point.
    Returns (summary_string, sorted_scored_sentences_list).
    """
    text = clean_text(text)
    sentences = sent_tokenize(text)

    if not sentences:
        return "No sentences found in the input.", []

    # Cap at available sentences
    num_sentences = min(num_sentences, len(sentences))

    freq_table = build_frequency_table(sentences)
    if not freq_table:
        return "Could not extract meaningful words from the text.", []

    scores = score_sentences(sentences, freq_table)

    # Top-N sentence indices (preserving original order)
    top_indices = set(
        heapq.nlargest(num_sentences, scores, key=lambda i: scores[i])
    )
    summary = " ".join(
        sentences[i] for i in sorted(top_indices)
    )

    # Sorted scored list for UI display
    sorted_scored = sorted(
        [(sentences[i], scores[i]) for i in scores],
        key=lambda x: x[1],
        reverse=True
    )

    return summary, sorted_scored


# ── Stats helper ─────────────────────────────────────────────────────────────

def get_stats(original: str, summary: str) -> dict:
    original_clean = clean_text(original)
    sentences_in = sent_tokenize(original_clean)
    words_in = [w for w in word_tokenize(original_clean) if w.isalpha()]
    words_out = [w for w in word_tokenize(summary) if w.isalpha()]

    return {
        "input_words": len(words_in),
        "summary_words": len(words_out),
        "input_sents": len(sentences_in),
        "summary_sents": len(sent_tokenize(summary)) if summary else 0,
    }
