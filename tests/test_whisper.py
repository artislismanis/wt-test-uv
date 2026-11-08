from wt_test_uv import whisper


def test_whisper_mixed_case():
    assert whisper("Hi") == "hi..."


def test_whisper_lowercase():
    assert whisper("hello") == "hello..."


def test_whisper_empty_string():
    assert whisper("") == "..."


def test_whisper_keeps_punctuation():
    assert whisper("HI!") == "hi!..."
