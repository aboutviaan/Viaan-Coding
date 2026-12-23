import argparse
import math
import struct
import wave
from pathlib import Path


SAMPLE_RATE = 44100

PRESETS = {
    "happy": ("C4:1 D4:1 E4:1 G4:1 E4:1 D4:1 C4:2", "triangle"),
    "calm": ("C4:2 E4:2 G4:2 E4:2 C4:2", "sine"),
    "space": ("C3:1 G3:1 C4:2 A#3:1 G3:1 C3:2", "sine"),
    "battle": ("C4:.5 C4:.5 G4:.5 G4:.5 A4:.5 G4:1 F4:.5 E4:.5 D4:2", "square"),
}


NOTE_FREQUENCIES = {
    "C": 261.63,
    "C#": 277.18,
    "D": 293.66,
    "D#": 311.13,
    "E": 329.63,
    "F": 349.23,
    "F#": 369.99,
    "G": 392.00,
    "G#": 415.30,
    "A": 440.00,
    "A#": 466.16,
    "B": 493.88,
}


def note_frequency(note):
    note = note.strip().upper()
    if note in {"R", "REST"}:
        return 0.0

    for name in sorted(NOTE_FREQUENCIES, key=len, reverse=True):
        if note.startswith(name):
            octave_text = note[len(name):]
            if octave_text:
                octave = int(octave_text)
                return NOTE_FREQUENCIES[name] * (2 ** (octave - 4))
            return NOTE_FREQUENCIES[name]
    raise ValueError(f"Unknown note: {note}")


def oscillator(sample_number, frequency, wave_type):
    phase = (sample_number / SAMPLE_RATE) * frequency
    position = phase - math.floor(phase)
    if wave_type == "sine":
        return math.sin(2 * math.pi * position)
    if wave_type == "square":
        return 1.0 if position < 0.5 else -1.0
    if wave_type == "triangle":
        return 2 * abs(2 * position - 1) - 1
    if wave_type == "saw":
        return 2 * position - 1
    raise ValueError(f"Unknown wave type: {wave_type}")


def make_note(frequency, duration, wave_type):
    sample_count = int(SAMPLE_RATE * duration)
    samples = []
    for index in range(sample_count):
        if frequency == 0:
            value = 0.0
        else:
            value = oscillator(index, frequency, wave_type)

        progress = index / sample_count
        attack = min(1.0, progress * 12)
        release = min(1.0, (1.0 - progress) * 8)
        envelope = attack * release
        samples.append(value * 0.28 * envelope)
    return samples


def parse_notes(text):
    parsed = []
    for item in text.split():
        if ":" in item:
            note, beat_text = item.rsplit(":", 1)
        else:
            note, beat_text = item, "1"
        parsed.append((note, float(beat_text)))
    return parsed


def render(notes, bpm, wave_type):
    beat_seconds = 60.0 / bpm
    audio = []
    for note, beats in notes:
        frequency = note_frequency(note)
        audio.extend(make_note(frequency, beat_seconds * beats, wave_type))
    return audio


def save_wav(filename, samples):
    path = Path(filename)
    if path.suffix.lower() != ".wav":
        path = path.with_suffix(".wav")

    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for sample in samples:
            clipped = max(-1.0, min(1.0, sample))
            frames.extend(struct.pack("<h", int(clipped * 32767)))
        output.writeframes(frames)
    return path


def main():
    parser = argparse.ArgumentParser(description="Create music and save it as a WAV file.")
    parser.add_argument(
        "--preset",
        choices=PRESETS,
        help="Use a built-in song (happy, calm, space, or battle)",
    )
    parser.add_argument(
        "--notes",
        help='Custom sequence, e.g. "C4:1 E4:1 G4:2 R:1"',
    )
    parser.add_argument("--bpm", type=float, default=120)
    parser.add_argument(
        "--wave",
        choices=("sine", "square", "triangle", "saw"),
        default=None,
        help="Oscillator shape",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output WAV filename (defaults to the preset name)",
    )
    args = parser.parse_args()

    if args.notes and args.preset:
        parser.error("Use --notes or --preset, not both")
    if args.preset:
        notes_text, preset_wave = PRESETS[args.preset]
        wave_type = args.wave or preset_wave
    else:
        notes_text = args.notes or PRESETS["happy"][0]
        wave_type = args.wave or "triangle"

    try:
        notes = parse_notes(notes_text)
        samples = render(notes, args.bpm, wave_type)
        if args.output:
            output_filename = args.output
        elif args.preset:
            output_filename = f"{args.preset}.wav"
        elif args.notes:
            output_filename = "custom.wav"
        else:
            output_filename = "happy.wav"
        output_path = save_wav(output_filename, samples)
    except (ValueError, OverflowError) as error:
        parser.error(str(error))

    print(f"Created {output_path}")
    print(f"Length: {len(samples) / SAMPLE_RATE:.2f} seconds")


if __name__ == "__main__":
    main()
