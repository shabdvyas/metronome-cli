# Metronome CLI

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

A terminal metronome that keeps perfect time at any tempo — print a beat schedule, play it live, or export a click-track WAV file.

## Features

- Any BPM from 20 to 300, any time signature
- Accent on beat 1 of every bar
- Live playback mode with real timing
- Export a click-track WAV file (stdlib synthesis, no downloads)

## How to Run

```bash
python3 metronome_cli.py --bpm 120 --beats 4 --bars 2
```

## Example Output

```
Metronome: 120 BPM, 4/4 time, 2 bar(s)
Beat interval: 0.500 seconds
Bar 1  Beat 1  @   0.00s  ACCENT
Bar 1  Beat 2  @   0.50s  tick
Bar 1  Beat 3  @   1.00s  tick
Bar 1  Beat 4  @   1.50s  tick
Bar 2  Beat 1  @   2.00s  ACCENT
```

## Author

**Shabd Vyas** — Junior AI Engineer
