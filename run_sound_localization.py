"""Run the sound localization evaluator with the bundle's Torchaudio version."""

from pathlib import Path
import runpy
import sys

from torchaudio import functional


def main():
    # The original filter uses the HTK mel scale, the default in melscale_fbanks.
    if not hasattr(functional, "create_fb_matrix"):
        functional.create_fb_matrix = functional.melscale_fbanks

    source_dir = Path(__file__).resolve().parent / "05_sound_localization"
    sys.path.insert(0, str(source_dir))
    runpy.run_path(str(source_dir / "MicPairTraining_test_DOA.py"), run_name="__main__")


if __name__ == "__main__":
    main()
