"""Generate BizPilot sales pitch audio using OmniVoice.

This script reads the BizPilot sales pitch script and generates a high-quality
voiceover using OmniVoice. You can optionally clone a voice from a reference
audio clip or use voice design attributes.

Usage:
    # Auto voice (no reference audio required):
    python generate_pitch.py --output bizpilot_pitch.wav

    # Voice cloning from a reference audio clip:
    python generate_pitch.py \
        --ref_audio path/to/reference.wav \
        --ref_text "Transcription of the reference audio." \
        --output bizpilot_pitch.wav

    # Voice design (describe the voice you want):
    python generate_pitch.py \
        --instruct "male, confident, american accent" \
        --output bizpilot_pitch.wav
"""

import argparse
import logging
import pathlib

import soundfile as sf
import torch

from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.common import get_best_device

SCRIPT_DIR = pathlib.Path(__file__).parent
DEFAULT_SCRIPT = SCRIPT_DIR / "script.txt"


def get_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate BizPilot sales pitch audio with OmniVoice.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--model",
        type=str,
        default="k2-fsa/OmniVoice",
        help="Model checkpoint path or HuggingFace repo id.",
    )
    parser.add_argument(
        "--script",
        type=str,
        default=str(DEFAULT_SCRIPT),
        help="Path to the sales pitch script text file.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="bizpilot_pitch.wav",
        help="Output WAV file path.",
    )
    # Voice cloning
    parser.add_argument(
        "--ref_audio",
        type=str,
        default=None,
        help="Reference audio file for voice cloning (3–10 seconds recommended).",
    )
    parser.add_argument(
        "--ref_text",
        type=str,
        default=None,
        help="Transcription of the reference audio. If omitted, Whisper will "
        "auto-transcribe it.",
    )
    # Voice design
    parser.add_argument(
        "--instruct",
        type=str,
        default=None,
        help="Voice design attributes, e.g. 'male, confident, american accent'.",
    )
    # Generation parameters
    parser.add_argument(
        "--speed",
        type=float,
        default=1.0,
        help="Speaking rate. >1.0 is faster, <1.0 is slower.",
    )
    parser.add_argument(
        "--num_step",
        type=int,
        default=32,
        help="Number of diffusion steps. Use 16 for faster (slightly lower quality).",
    )
    parser.add_argument(
        "--device",
        type=str,
        default=None,
        help="Inference device (e.g. 'cuda:0', 'mps', 'cpu'). Auto-detected if omitted.",
    )
    return parser


def main():
    logging.basicConfig(
        format="%(asctime)s %(levelname)s [%(filename)s:%(lineno)d] %(message)s",
        level=logging.INFO,
        force=True,
    )

    args = get_parser().parse_args()

    # Load the sales pitch script
    script_path = pathlib.Path(args.script)
    if not script_path.exists():
        raise FileNotFoundError(f"Script file not found: {script_path}")
    text = script_path.read_text(encoding="utf-8").strip()
    logging.info(f"Loaded script ({len(text)} characters) from {script_path}")

    device = args.device or get_best_device()
    logging.info(f"Loading OmniVoice model from '{args.model}' on {device} ...")
    model = OmniVoice.from_pretrained(
        args.model, device_map=device, dtype=torch.float16
    )

    logging.info("Generating audio ...")
    audios = model.generate(
        text=text,
        ref_audio=args.ref_audio,
        ref_text=args.ref_text,
        instruct=args.instruct,
        speed=args.speed,
        num_step=args.num_step,
    )

    sf.write(args.output, audios[0], model.sampling_rate)
    logging.info(f"Audio saved to '{args.output}'")


if __name__ == "__main__":
    main()
