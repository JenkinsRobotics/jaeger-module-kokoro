# Release 0.16.0 — December 2, 2026

Release CI follow-up: install the tested JaegerOS revision before resolving this
module. Fresh GitHub runners failed dependency resolution for the unpublished
framework before considering the bootstrap extra. Runtime/package contents and
the published version tag are unchanged.

Reconciles `master` with the newer `dev` implementation, retaining Apple MLX
compute selection, language pipelines, timed speech poses and audio trimming.
The distribution version advances from 0.15.0 to 0.16.0; the existing module
wire-contract version remains 2.0.0, preserving its hierarchical topics.

Validation: 54 passed, one skipped and two model/slow checks deselected. A clean
wheel includes the module manifest and contains no bytecode. No new model-weight
download, audio-device qualification or perceptual voice-quality test was run.

# Timed speech poses — December 1, 2026

Version 0.15.0 extends SpeechChunk.marks with aa/ee/ih/oh/ou vowel poses,
in addition to existing p (m/b/p closure) and f (f/v tuck). All timestamps
come from the synthesizer's own phoneme durations, are chunk-relative seconds,
and shift with audio trimming. The ndarray audio interface is unchanged;
consumers must ignore mark kinds they do not render. Voices without durations
still return ordinary audio with no guessed text alignment.

