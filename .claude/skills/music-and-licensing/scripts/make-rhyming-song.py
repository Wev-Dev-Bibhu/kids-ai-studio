#!/usr/bin/env python3
"""Deterministically synthesise the required background rhyming-song bed.

Pure standard library (wave, math, array, argparse) — no third-party modules, so
it runs with the system `python3` a media-producer has on PATH. Creates an
original, licence-clean verse/chorus song in a fixed key and metre with a
language-neutral hummed hook. It is mixed later as a bed ducked under the
narration by video-assembly (Stage 3, volume=0.18). No network, no samples, no
RNG: every tone is computed deterministically, so a given duration yields
byte-identical output on every run.

Usage:
  python3 make-rhyming-song.py <seconds> <out.wav>

Structure: a fixed 8-bar loop — 4 bars verse (AABB rhyme phrases, melody rises)
then 4 bars chorus (hook returns) — repeated to fill <seconds>. Tempo, key and
seed-free computation are what make the output byte-reproducible.
"""
import argparse
import array
import math
import os
import sys
import wave

SR = 22050
BPM = 100.0
BEAT = 60.0 / BPM

# C major pitch set (Hertz)
C4, F4, G4 = 261.63, 349.23, 392.00
C5, D5, E5, G5 = 523.25, 587.33, 659.25, 783.99

# Verse phrases 1-4 (AABB rhyme family); chorus returns to the hook.
VERSE = [[C5, D5, E5, D5], [E5, D5, C5, C5], [G5, E5, D5, E5], [D5, C5, D5, C5]]
CHORUS = [[E5, E5, D5, C5], [D5, E5, G5, E5], [E5, D5, C5, D5], [C5, C5, C5, C5]]
BASS = [C4, F4, G4, C4]  # one root per bar: C - F - G - C

TWO_PI = 2.0 * math.pi


def tone(freq, dur, amp=0.2, attack=0.012, decay=None, vib=0.0):
    """One music-box-style note: sine + gentle 2nd harmonic, with an envelope."""
    n = int(dur * SR)
    if n <= 0:
        return []
    a = max(1, int(attack * SR))
    dsec = decay if decay is not None else dur * 0.9
    dn = max(1, int(dsec * SR))
    sig = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / SR
        f = freq * (1.0 + vib * math.sin(TWO_PI * 5.2 * t))
        phase += TWO_PI * f / SR
        s = math.sin(phase) + 0.18 * math.sin(2.0 * phase)
        env = (i / a) if i < a else 1.0
        if i >= n - dn:
            env *= ((n - i) / dn) ** 1.6
        sig[i] = s * env * amp
    return sig


def add(buf, sig, at):
    """Mix a note into the buffer starting at `at` seconds."""
    start = int(at * SR)
    n = len(buf)
    for j, v in enumerate(sig):
        i = start + j
        if i >= n:
            break
        if i >= 0:
            buf[i] += v


def phrase(buf, pos, notes, hum=False):
    for k, f in enumerate(notes):
        add(buf, tone(f, BEAT * 0.92, amp=0.15), pos + k * BEAT)
    if hum:  # sustained language-neutral hum under the chorus hook
        add(buf, tone(notes[0] / 2.0, BEAT * 3.6, amp=0.07, attack=0.05, vib=0.006), pos)


def make_song(total_seconds):
    n = int(total_seconds * SR) + 1
    buf = [0.0] * n
    pos = 1.0
    while pos < total_seconds - 1.0:
        for pi, notes in enumerate(VERSE):
            phrase(buf, pos + pi * 4 * BEAT, notes)
            add(buf, tone(BASS[pi], 4 * BEAT, amp=0.09, attack=0.05), pos + pi * 4 * BEAT)
        for pi, notes in enumerate(CHORUS):
            phrase(buf, pos + (4 + pi) * 4 * BEAT, notes, hum=True)
            add(buf, tone(BASS[pi], 4 * BEAT, amp=0.09, attack=0.05),
                pos + (4 + pi) * 4 * BEAT)
        pos += 8 * 4 * BEAT
    # audible steady pulse a child can clap to
    p = 1.0
    while p < total_seconds - 1.0:
        add(buf, tone(1000.0, 0.05, amp=0.035, decay=0.04), p)
        p += BEAT
    fi = min(int(1.5 * SR), n)
    for i in range(fi):
        buf[i] *= i / fi
    fo = min(int(2.5 * SR), n)
    for i in range(fo):
        buf[n - fo + i] *= 1.0 - (i / (fo - 1) if fo > 1 else 1.0)
    return buf


def write_wav(path, samples):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    pcm = array.array("h")
    for v in samples:
        x = v * 0.9
        if x > 1.0:
            x = 1.0
        elif x < -1.0:
            x = -1.0
        pcm.append(int(x * 32767.0))
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


LYRIC_SHEET = """\
Rhyming-song bed — verse/chorus, AABB rhyme, C major, 100 BPM 4/4
Verse   [rhyme_group A]  Line 1 ......
        [rhyme_group A]  Line 2 ......
        [rhyme_group B]  Line 3 ......
        [rhyme_group B]  Line 4 ......
Chorus  [hook returns, same words each time — language-neutral la/tra hum]
        'La-la, tra-la, la-la-la'  (singable, language-neutral)
"""


def license_stanza(path, seconds):
    return (
        '{\n'
        '  "asset": "%s",\n'
        '  "source": "original composition - synthesised with the Python '
        'standard library (scripts/make-rhyming-song.py)",\n'
        '  "license_type": "original",\n'
        '  "license_url": null,\n'
        '  "attribution_text": null,\n'
        '  "acquired_date": "<YYYY-MM-DD>",\n'
        '  "model_or_track_version": "v1 - verse/chorus rhyming song, C major, '
        '100 BPM, %ds"\n}'
    ) % (path, int(seconds))


def main():
    ap = argparse.ArgumentParser(description="Synthesise the background rhyming song.")
    ap.add_argument("seconds", type=float, help="programme length in seconds")
    ap.add_argument("out", help="output WAV path")
    args = ap.parse_args()
    write_wav(args.out, make_song(args.seconds))
    print("OK: wrote %s (%ss)" % (args.out, int(args.seconds)))
    print(LYRIC_SHEET)
    print("license-records.json stanza:")
    print(license_stanza(args.out, args.seconds))


if __name__ == "__main__":
    main()
