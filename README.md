# Video Editing Skills for Claude Code, Codex, Cursor and OpenClaw

A collection of agent skills for working with talking-head video (YouTube videos, course lessons, product demos, video podcasts, vlogs). Each skill lives in its own folder under [`skills/`](skills/) and runs locally on your machine with Python and ffmpeg. No paid API required. MIT licensed.

| Skill | What it does |
|---|---|
| [`video-editing-skill`](skills/video-editing-skill/) | Edits a raw recording into a finished MP4: picks the natural takes, removes repeated explanations, restarts, fillers and dead air, tightens the joins, levels the audio, and writes captions and chapters |
| [`pick-thumbnail-frame`](skills/pick-thumbnail-frame/) | Picks one real, flattering frame of the speaker looking into the camera and exports it at the original framing for a thumbnail |

More skills will be added here over time.

```bash
npx skills add busycaesar/Video_Editing_Skills -g -a claude-code -y
```

> Based on [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) by Frank Heijdenrijk. See [Credits](#credits).

![Before and after frames from a NASA interview, above a timeline of kept and cut time: 6:39 edited to 5:57, 11% shorter, with the interview's question cards kept](skills/video-editing-skill/examples/nasa-interview/showcase.png)

*A 6:39 interview edited to 5:57 in [`examples/nasa-interview/`](skills/video-editing-skill/examples/nasa-interview/) (youtube style): 11% shorter, 12 cuts, -14 LUFS, 7 chapters. Footage: the public-domain NASA Goddard video "OSIRIS-REx Flight Operations Interviews: Olivia Billett". Footage courtesy of NASA. This project is not endorsed by NASA.*

## Contents

- [Install](#install)
- [Requirements](#requirements)
- [Video editing skill](#video-editing-skill)
- [Pick thumbnail frame](#pick-thumbnail-frame)
- [What's inside](#whats-inside)
- [Credits](#credits)
- [License](#license)

## Install

**Claude Code**

```bash
npx skills add busycaesar/Video_Editing_Skills -g -a claude-code -y
```

**Codex, Cursor and other agents:** run `npx skills add busycaesar/Video_Editing_Skills` and pick your agent, or copy the folders under `skills/` into your agent's skills directory.

**GitHub CLI:** `gh skill install busycaesar/Video_Editing_Skills video-editing-skill` (repeat with `pick-thumbnail-frame`)

## Requirements

Python 3.8 or newer, ffmpeg (any build) and Pillow. Works on Mac, Windows and Linux; a CI workflow transcribes, plans and renders a test video on all three.

| System | ffmpeg | Pillow |
|---|---|---|
| macOS | `brew install ffmpeg` | `pip install pillow` |
| Windows | `winget install ffmpeg` | `pip install pillow` |
| Linux (Debian, Ubuntu) | `sudo apt install ffmpeg` (or your distro's package manager) | `pip install pillow` |

On Windows, use `py` instead of `python3`.

Transcription, pick one:

- `pip install faster-whisper`: free and private, roughly half to one times the video's length on a laptop with `--model small`.
- `pip install openai-whisper`: used automatically when faster-whisper isn't installed, or when you pass a cached checkpoint with `--model /path/to/model.pt`.
- `GROQ_API_KEY` or `OPENAI_API_KEY`: fast, but the audio is sent to that provider.
- An existing `.srt` or `.vtt` file with `--from`: instant, but word timing is estimated and most "um"s are missing.

Run `python3 skills/video-editing-skill/scripts/check_setup.py` to see what your machine has and what's missing.

The skills need an agent that can run ffmpeg on your computer (Claude Code, Codex, Cursor, OpenClaw or similar). They can't edit real videos inside the claude.ai browser sandbox.

## Video editing skill

Give your agent a video ("edit walkthrough.mp4") and it delivers a verified, finished MP4. It makes the editorial decisions itself instead of asking a questionnaire or waiting for a render confirmation. If you ask to review the script, compare alternatives, or stop at the plan, it does that instead.

1. **Checks the machine** with `check_setup.py`.
2. **Transcribes with word timestamps**, prompting the transcriber to write fillers down and passing `--terms` so names are spelled right.
3. **Chooses what the viewer hears:**
   - **Whole takes:** keeps the complete, fluent delivery over a visible script-reading rehearsal, even when the good take came first.
   - **Restarts and pronunciation:** when you correct a word or restart a phrase mid-sentence, keeps the second, corrected delivery and splices at the shared grammatical boundary.
   - **Repeated explanations:** compares passages by meaning, even minutes apart, keeps the clearest one and retains unique examples and caveats from the other.
   - **Fillers:** removes audible "uh", "um", "ah" and hesitation sounds, including ones the transcript dropped, checked against the audio.
4. **Plans and renders** with `edit_video.py`, checking the plan internally first.
5. **Tightens every join** (the `smooth` style, now the default): measures the quiet on both sides of each cut and trims the combined pause to a brief beat, so one sentence flows into the next.
6. **Checks its own work:** the opening, transitions, corrected names and sign-off in sequence, the biggest joins in `cuts.jpg`, the warnings in `manifest.json`, and that the final audio and video durations agree within a frame. It re-renders when a splice sounds wrong.

### Editing styles

| | smooth (default) | youtube | tight | podcast |
|---|---|---|---|---|
| Pauses shortened when longer than | 0.30 s | 0.50 s | 0.30 s | 0.80 s |
| Beat kept mid-sentence | 0.12 s | 0.30 s | 0.22 s | 0.40 s |
| Beat kept after a sentence | 0.16 s | 0.45 s | 0.25 s | 0.60 s |
| Beat kept at a long gap or card | 0.22 s | 0.90 s | 0.50 s | 1.00 s |
| Smallest pause worth cutting | 0.12 s | 0.40 s | 0.25 s | 0.60 s |
| Punch-in | off | 1.10x | 1.15x | off |
| Loudness | -14 LUFS | -14 LUFS | -14 LUFS | -16 LUFS |

Pauses aren't deleted to zero. They shrink to a natural beat of real room sound. The smooth style also trims the combined quiet across each join to about 0.10 s when the audio allows it.

### Edit spec

The agent writes an `edit.json` and runs:

```bash
python3 scripts/edit_video.py edit.json --transcript work/transcript.json --out edited/ --plan
python3 scripts/edit_video.py edit.json --transcript work/transcript.json --out edited/
```

Useful keys (the full schema is at the top of [`scripts/edit_video.py`](skills/video-editing-skill/scripts/edit_video.py)):

- `cut`: word-based ranges to remove, each `[start, end, reason]`.
- `exact_cut`: a verified source-time interval the transcript missed (an untranscribed filler, residual dead air).
- `keep`: protected ranges that are never cut.
- `replace`: fixes misheard names in the captions.
- `style`, `pauses`, `extra_fillers`, `stutters`, `retakes`, `voiced_gaps`, `punch_in`, `captions`, `chapters`, `format`.

### Output

- **`edited.mp4`:** H.264 and AAC at the source resolution and frame rate, frame-exact cuts with 4 ms fades, audio cleaned and levelled to the style's loudness.
- **`captions.srt`:** timed to the edited video, at most 2 lines of 42 characters.
- **`chapters.txt`:** YouTube chapters on the edited timeline, first at 0:00.
- **Optional:** burned captions (`"captions": {"burn": true}`) and a 1080x1920 vertical version (`"format": "vertical"`).
- **`cuts.jpg`, `edit-report.md`, `manifest.json`:** the biggest joins, every removal over a second with its reason, and warnings for sync, pace and loudness.

All thresholds and the audio chain are in [`references/editing-rules.md`](skills/video-editing-skill/references/editing-rules.md).

### Posting (optional)

Publishing is a separate request. When asked, the agent can post the edited video to YouTube, TikTok, Instagram Reels, Facebook and LinkedIn through [WoopSocial](https://woopsocial.com), and it confirms the account, post and visibility before anything is sent. The steps are in [`references/woopsocial.md`](skills/video-editing-skill/references/woopsocial.md). WoopSocial doesn't send caption files, so upload `captions.srt` in YouTube Studio yourself.

## Pick thumbnail frame

Ask your agent for a thumbnail from a video and it picks one real frame, not a generated image:

- Scans the direct-to-camera sections (greetings, pauses between sentences, the sign-off) and compares nearby frames on a private contact sheet.
- Checks the eyes at full size and favours clear eye contact, open eyes, a relaxed brow and a natural slight smile. It rejects blinks, motion blur and mid-syllable mouth shapes.
- Exports the chosen frame with ffmpeg at the original field of view, aspect ratio and dimensions, with no retouching.
- Prefers the edited video, using the original for better quality at the same moment when both are available, and reports the timestamp against the file actually used.

## What's inside

| Path | What it does |
|---|---|
| `skills/video-editing-skill/SKILL.md` | The editing workflow the agent follows |
| `skills/video-editing-skill/scripts/check_setup.py` | Checks Python, ffmpeg, Pillow and transcription routes |
| `skills/video-editing-skill/scripts/transcribe.py` | Word-timestamped transcription (faster-whisper, Whisper, Groq, OpenAI, or an existing SRT/VTT) |
| `skills/video-editing-skill/scripts/edit_video.py` | Plans and renders the edit, captions, chapters, report and manifest |
| `skills/video-editing-skill/scripts/upload_parts.py` | Uploads the edited video to a WoopSocial upload session |
| `skills/video-editing-skill/references/` | Editing rules and the posting workflow |
| `skills/video-editing-skill/examples/nasa-interview/` | A worked example on public-domain NASA footage |
| `skills/video-editing-skill/evals/evals.json` | Test scenarios for the skill |
| `skills/pick-thumbnail-frame/SKILL.md` | The thumbnail-frame workflow |

## Credits

The video editing skill started as a fork of [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) by Frank Heijdenrijk and the team behind WoopSocial, released under the MIT License. That project provided the original transcription, planning, rendering, captions, chapters and posting workflow. This repository builds on it with the smooth style and join tightening, `exact_cut`, autonomous take selection, the Whisper fallback, and new skills.

Poppins is under the SIL Open Font License (`skills/video-editing-skill/fonts/OFL-Poppins.txt`). The example footage is the NASA Goddard video "OSIRIS-REx Flight Operations Interviews: Olivia Billett" (GSFC_20201019_M13740_OliviaBillett), from [images.nasa.gov](https://images.nasa.gov/details/GSFC_20201019_M13740_OliviaBillett). NASA material is generally not subject to copyright in the United States; this project is not endorsed by NASA.

## License

MIT. See [`LICENSE`](LICENSE). The original copyright notice is kept, as the MIT License requires.
