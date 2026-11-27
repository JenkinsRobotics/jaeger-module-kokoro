"""Real laughs and the like: a tag in the text ([laugh]) plays a recorded clip from the voice's own sound bank
(jaeger_kokoro_tts/sounds/<voice>/<tag>*.wav), never the word read aloud."""
import wave

import numpy as np

from jaeger_kokoro_tts import engine


def _wav(path, seconds, rate=24000):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes((np.full(int(seconds * rate), 0.25) * 32767).astype('<i2').tobytes())


def test_a_tag_splits_the_line_and_names_its_clip(tmp_path):
    (tmp_path / 'af_heart').mkdir(); _wav(tmp_path / 'af_heart' / 'laugh.wav', 0.5)
    bank = engine.SoundBank(tmp_path)
    assert list(bank.segments('That is so funny [laugh] really.', 'af_heart')) == [
        ('text', 'That is so funny'), ('sound', 'laugh'), ('text', 'really.')]


def test_a_tag_with_no_clip_for_this_voice_is_left_out_not_read_aloud(tmp_path):
    bank = engine.SoundBank(tmp_path)
    assert list(bank.segments('Ha [laugh] okay.', 'am_adam')) == [('text', 'Ha'), ('text', 'okay.')]
    assert list(bank.segments('See note [1] here.', 'af_heart')) == [('text', 'See note [1] here.')]


def test_takes_take_turns_and_come_at_the_voices_rate(tmp_path):
    (tmp_path / 'af_heart').mkdir()
    _wav(tmp_path / 'af_heart' / 'laugh.wav', 0.5); _wav(tmp_path / 'af_heart' / 'laugh-2.wav', 1.0, rate=48000)
    bank = engine.SoundBank(tmp_path)
    lengths = [len(bank.clip('laugh', 'af_heart')) for _ in range(3)]
    assert lengths == [12000, 24000, 12000]   # each take in turn, 48 kHz brought to 24 kHz
    assert bank.names('af_heart') == ['laugh']
