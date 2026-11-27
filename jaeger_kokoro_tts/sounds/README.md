# Sounds that are not words

One folder per Kokoro voice. `<tag>.wav`, `<tag>-2.wav`, ... are takes of one sound, played in turn wherever a line
has `[tag]` (engine.SoundBank). Swap a sound by replacing its file; point `JAEGER_KOKORO_SOUNDS` at another bank.

## af_heart (2026-11-26)
Rendered by Chatterbox Turbo (MIT) in the Heart voice, from a lone tag with no words, 6 tries per tag, takes with
words in them dropped (Whisper), trimmed to the sound plus 50 ms. 24 kHz mono 16-bit. Scores and prompts:
`scores-af_heart.json` (voice-lab, jaeger-module-omni/runtime/voice-lab/render_heart_clips.py).

| Tag | Prompt | Takes | Whisper heard |
|---|---|---|---|
| laugh | [laugh] | 3 | *laughs*, Haha., Hehehehe. |
| giggle | [happy] [laugh] | 3 | *laughs* ×3 |
| chuckle | [chuckle] | 3 | *laughs*, Haha, *laughs* |
| gasp | [gasp] | 3 | *gasp*, Ah., *gasp* |
| sigh | [sigh] | 2 | *sigh* ×2 |
| sniff | [sigh] (heard as a sniff) | 1 | *sniff* |
| snicker | [sarcastic] [laugh] | 2 | *laughs* ×2 |

Left out: cry (no take was heard as crying). Speaker similarity cannot rank wordless half-second sounds, so the order of
takes is arbitrary. Nobody has judged these by ear yet.
