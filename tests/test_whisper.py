from wt_test_uv import whisper


def test_whisper():
    assert whisper("Hello") == "hello..."
