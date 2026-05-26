# BizPilot Sales Pitch — OmniVoice Example

This example demonstrates how to use **OmniVoice** to generate a professional
voiceover for the **BizPilot** AI Business Secretary sales pitch.

> **BizPilot** is an AI Business Secretary that replies to clients, generates
> quotes, sends invoices, and chases late payments — automatically, through
> WhatsApp — paired with a full business dashboard for reports, customer history,
> job cards, and settings.

---

## Files

| File | Description |
|---|---|
| [`script.txt`](script.txt) | The BizPilot sales pitch script |
| [`generate_pitch.py`](generate_pitch.py) | Python script that generates the audio voiceover with OmniVoice |

---

## Quick Start

### 1. Install OmniVoice

```bash
pip install omnivoice
```

> See the [main README](../../README.md) for full installation instructions
> including GPU setup.

### 2. Generate the voiceover

**Auto voice** (OmniVoice picks a voice automatically):

```bash
python examples/bizpilot/generate_pitch.py --output bizpilot_pitch.wav
```

**Voice cloning** (clone a voice from a short reference clip):

```bash
python examples/bizpilot/generate_pitch.py \
    --ref_audio path/to/reference.wav \
    --ref_text "Transcription of the reference audio." \
    --output bizpilot_pitch.wav
```

> Tip: Use a 3–10 second reference clip in the same language as the script for
> best cloning quality. If you omit `--ref_text`, Whisper will auto-transcribe
> it for you.

**Voice design** (describe the voice using attributes):

```bash
python examples/bizpilot/generate_pitch.py \
    --instruct "male, confident, american accent" \
    --output bizpilot_pitch.wav
```

Supported voice design attributes include gender, age, pitch, style (e.g.
`whisper`), English accents (American, British, Australian, …), and Chinese
dialects. See [docs/voice-design.md](../../docs/voice-design.md) for the full
attribute reference.

### 3. Optional: adjust generation parameters

```bash
python examples/bizpilot/generate_pitch.py \
    --instruct "female, warm, british accent" \
    --speed 0.95 \       # slightly slower for a more deliberate delivery
    --num_step 32 \      # diffusion steps (16 for faster, 32 for higher quality)
    --output bizpilot_pitch.wav
```

---

## Customising the Script

Edit [`script.txt`](script.txt) to tailor the pitch to your audience or add
additional paragraphs. OmniVoice handles long-form text natively, so the full
script is passed as a single input.

---

## Using the Output in a Presentation

Once you have `bizpilot_pitch.wav`, you can pair it with an avatar video
(e.g. generated with Kling.ai or a similar platform) to create a fully
lip-synced, lifelike sales presentation. The WAV file produced by OmniVoice is
at 24 kHz and compatible with all major video editing and avatar tools.
