#!/usr/bin/env python3
"""Metronome CLI - keep perfect time at any tempo.

Prints a beat schedule for a given BPM and time signature, and can
optionally write a click-track WAV file (stdlib wave + math only).
"""
import argparse
import math
import struct
import time
import wave


def beat_times(bpm, beats_per_bar, bars):
    """Return a list of (bar, beat, time_seconds) tuples."""
    interval = 60.0 / bpm
    out = []
    for bar in range(1, bars + 1):
        for beat in range(1, beats_per_bar + 1):
            index = (bar - 1) * beats_per_bar + (beat - 1)
            out.append((bar, beat, index * interval))
    return out


def write_click_track(path, bpm, beats_per_bar, bars, sample_rate=44100):
    """Write a click-track WAV: high click on beat 1, low click otherwise."""
    interval = 60.0 / bpm
    total = interval * beats_per_bar * bars
    frames = int(total * sample_rate)
    samples = [0] * frames

    def click(start, freq, length=0.05, volume=0.8):
        n = int(length * sample_rate)
        for i in range(n):
            pos = int(start * sample_rate) + i
            if pos < frames:
                env = 1.0 - (i / n)
                samples[pos] += int(volume * 32767 * env * math.sin(2 * math.pi * freq * i / sample_rate))

    for bar, beat, t in beat_times(bpm, beats_per_bar, bars):
        click(t, 2000 if beat == 1 else 1000)
    data = b"".join(struct.pack("<h", max(-32768, min(32767, s))) for s in samples)
    with wave.open(path, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(data)
    return path


def main():
    p = argparse.ArgumentParser(description="Metronome CLI - keep perfect time.")
    p.add_argument("--bpm", type=float, default=120, help="Tempo in beats per minute (default: 120)")
    p.add_argument("--beats", type=int, default=4, help="Beats per bar (default: 4)")
    p.add_argument("--bars", type=int, default=2, help="Number of bars (default: 2)")
    p.add_argument("--play", action="store_true", help="Play live with real timing (waits between beats)")
    p.add_argument("--wav", metavar="FILE", help="Also write a click-track WAV file")
    args = p.parse_args()

    if not 20 <= args.bpm <= 300:
        raise SystemExit("BPM must be between 20 and 300.")
    if args.beats < 1 or args.bars < 1:
        raise SystemExit("Beats and bars must be at least 1.")

    print(f"Metronome: {args.bpm:g} BPM, {args.beats}/{args.beats} time, {args.bars} bar(s)")
    print(f"Beat interval: {60.0 / args.bpm:.3f} seconds")
    start = time.time()
    for bar, beat, t in beat_times(args.bpm, args.beats, args.bars):
        marker = "ACCENT" if beat == 1 else "tick"
        if args.play:
            wait = start + t - time.time()
            if wait > 0:
                time.sleep(wait)
        print(f"Bar {bar}  Beat {beat}  @ {t:6.2f}s  {marker}")
    if args.wav:
        write_click_track(args.wav, args.bpm, args.beats, args.bars)
        print(f"Click track saved to {args.wav}")


if __name__ == "__main__":
    main()
