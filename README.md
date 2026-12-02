# Video Editing Skills

Agent skills for editing talking-head videos and screen recordings (YouTube, courses, demos, podcasts). They run locally with Python and ffmpeg. No paid API required.

| Skill | What it does |
|---|---|
| [`edit-raw-video`](skills/edit-raw-video/) | Turns a raw recording into a finished MP4: picks the best takes, cuts repeats, fillers and dead air, tightens the joins, levels the audio, and writes captions and chapters |
| [`pick-thumbnail-frame`](skills/pick-thumbnail-frame/) | Picks a real frame of the speaker looking into the camera to use as a thumbnail |
| [`cut-out-reel`](skills/cut-out-reel/) | Cuts captioned vertical 9:16 reels from a finished video, either with a steady frame on the speaker or with the whole screen shown |

## Usage

Ask your agent:

- "Edit walkthrough.mp4"
- "Pick a thumbnail from walkthrough.mp4"
- "Make a reel from walkthrough.mp4" (add "show the whole screen" for screen recordings)

## Credits

- `edit-raw-video` is based on [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) by Frank Heijdenrijk (MIT).
- `cut-out-reel` is based on [WowClip](https://github.com/partyfly/wowclip) by partyfly and the WowClip contributors ([MIT](skills/cut-out-reel/LICENSE)).
- Poppins font under the SIL Open Font License.

## License

MIT. See [`LICENSE`](LICENSE).
