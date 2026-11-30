# Video Editing Skills

Agent skills for editing talking-head videos (YouTube, courses, demos, podcasts). They run locally with Python and ffmpeg. No paid API required.

| Skill | What it does |
|---|---|
| [`video-editing-skill`](skills/video-editing-skill/) | Turns a raw recording into a finished MP4: picks the best takes, cuts repeats, fillers and dead air, tightens the joins, levels the audio, and writes captions and chapters |
| [`pick-thumbnail-frame`](skills/pick-thumbnail-frame/) | Picks a real frame of the speaker looking into the camera to use as a thumbnail |

## Install

```bash
npx skills add busycaesar/Video_Editing_Skills -g -a claude-code -y
```

For other agents, run `npx skills add busycaesar/Video_Editing_Skills` and pick yours.

## Requirements

- Python 3.8+, ffmpeg and Pillow (`pip install pillow`)
- For transcription, either `pip install faster-whisper` (local) or set a `GROQ_API_KEY` or `OPENAI_API_KEY`

Run `python3 skills/video-editing-skill/scripts/check_setup.py` to see what's missing.

## Usage

Ask your agent: "edit walkthrough.mp4" or "pick a thumbnail from walkthrough.mp4".

## Credits

Based on [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) by Frank Heijdenrijk (MIT). Poppins font under the SIL Open Font License.

## License

MIT. See [`LICENSE`](LICENSE).
