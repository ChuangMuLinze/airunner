"""Unit tests for the TTS text-preparation helpers.

Issue #2502: ``strip_emoji_characters`` matched the range
``\U000024C2-\U0001F251``, which spans CJK ideographs and Hangul
syllables, so Japanese, Chinese and Korean text was emptied before
synthesis.
"""

from __future__ import annotations

import pytest

from airunner_services.utils.text.tts_preprocessing import strip_emoji_characters


@pytest.mark.parametrize(
    "text",
    [
        # Scripts wrongly matched by the old catch-all range.
        "こんにちは世界",
        "你好世界",
        "안녕하세요",
        "Привет",
        "English text, numbers 123 and punctuation!",
        "半角と全角の混在 ＡＢＣ",
    ],
)
def test_non_emoji_text_is_preserved(text: str) -> None:
    assert strip_emoji_characters(text) == text


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello 😀 world", "Hello  world"),
        ("😀😀", ""),
        ("I ❤️ you", "I  you"),
        ("🇺🇸 flag", " flag"),
        # Mixed scripts and emoji: only the emoji goes away.
        ("你好 😀 世界", "你好  世界"),
        ("안녕하세요 🎉", "안녕하세요 "),
    ],
)
def test_emoji_is_removed(text: str, expected: str) -> None:
    assert strip_emoji_characters(text) == expected
