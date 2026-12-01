# Timed speech poses — December 1, 2026

Version 0.15.0 extends SpeechChunk.marks with aa/ee/ih/oh/ou vowel poses,
in addition to existing p (m/b/p closure) and f (f/v tuck). All timestamps
come from the synthesizer's own phoneme durations, are chunk-relative seconds,
and shift with audio trimming. The ndarray audio interface is unchanged;
consumers must ignore mark kinds they do not render. Voices without durations
still return ordinary audio with no guessed text alignment.

