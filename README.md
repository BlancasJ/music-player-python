# DantMP Music Player (Python)

Music player application with Tkinter GUI, supporting MP3/M4A/MP4 playback. Built iteratively from a console player with WAV conversion to a full GUI with direct playback and playlist navigation.

## Context
- **Date:** 2019-2021
- **Type:** Personal Project

## Tech Stack
- Python 3
- Tkinter (GUI)
- Pygame (audio playback)
- Pydub (audio format conversion in early versions)

## How to Run
```bash
pip install pygame
python v4-final-player.py
```
Select a directory containing audio files (MP3, M4A, MP4) when prompted.

## Files (development progression)

| File | What it does |
|------|-------------|
| `v0-basic-player.py` | Console player with Tkinter directory selector. Converts MP3 to WAV via Pydub, caches in /cache. Commands: play, stop, pause, unpause, quit |
| `v1-console-player.py` | Same as v0 with Pygame init at startup and break command |
| `v2-gui-controls.py` | Full Tkinter GUI with buttons: Directory, Play, Pause, Resume, Stop, Next, Back. Still converts to WAV |
| `v3-direct-playback.py` | Removes Pydub dependency. Plays MP3/M4A/MP4 directly via Pygame mixer. All GUI controls |
| `v4-final-player.py` | **Final version.** Clean code, all controls (Directory, Play, Pause, Resume, Stop, Next, Back), direct playback, no external dependencies beyond Pygame |

### Utilities

| File | What it does |
|------|-------------|
| `mp3-to-wav-converter.py` | Standalone MP3 to WAV converter using Pydub |
| `simple-wav-test.py` | Minimal Pygame WAV playback test |
| `test-pydub-effects.py` | Pydub demo: volume adjustment, slicing, reversal, crossfade, fade, repeat, concatenation |
