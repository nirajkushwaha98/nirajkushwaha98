# AI Video Editing Workspace

This folder is my AI video editing workspace. Claude edits videos here using FFmpeg, Whisper, Remotion and Hyperframes.

## Folder map
| Folder | Purpose |
|---|---|
| `raw-videos/` | Original footage. Read-only: never modify or delete. |
| `references/` | Scripts, notes and docs for the current video. |
| `inspirations/` | Videos/links whose style I want to imitate. |
| `brand-kit/` | Logos, colors, fonts, intro/outro, brand voice (`brand.md`). |
| `assets/music`, `assets/sfx`, `assets/images`, `assets/fonts` | Reusable media. Log source and license of every downloaded file. |
| `skills/` | My editing recipes. Read relevant ones before editing. |
| `projects/` | One sub-folder per video; all working files live here. |
| `exports/` | Final rendered videos only. |

## Tools
FFmpeg (cuts, encode), yt-dlp (download reference videos), Whisper (transcripts/captions), Remotion and Hyperframes (motion graphics, captions, overlays), Openverse (music/SFX search, via `tools/openverse.py`). Run `tools/check-tools.sh` to verify everything.

## How I like my videos edited
Edit these defaults to match your taste:
- Fast pacing: cut silences and filler words; no dead air over ~0.4s.
- Word-by-word, large, high-contrast burned-in captions (vertical-safe area).
- Subtle SFX on transitions and emphasis; background music ducked under speech (-18 to -20 dB).
- Default formats: 9:16 1080x1920 for Shorts/Reels, 16:9 1920x1080 for YouTube. 30 fps.
- Always follow `brand-kit/brand.md` for colors, fonts and logo placement.

## Working rules
1. Start each video in `projects/<date>-<name>/`; never edit files in `raw-videos/`.
2. Transcribe with Whisper first; save the transcript next to the project.
3. Render finals to `exports/` with versioned names; keep previous versions.
4. Only use music/SFX/images with a known, usable license; record it in a `licenses.md`.
5. Ask before deleting anything or spending paid credits.
