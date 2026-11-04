from wt_test_uv import wave


def test_wave_world():
    assert wave("World") == "Waves at World"


def test_wave_other_name():
    assert wave("Artis") == "Waves at Artis"


def test_wave_empty_string():
    assert wave("") == "Waves at "
