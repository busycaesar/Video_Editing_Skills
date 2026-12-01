# Video Editing Skills

Agent skills for editing talking-head videos (YouTube, courses, demos, podcasts). They run locally with Python and ffmpeg. No paid API required.

| Skill | What it does |
|---|---|
| [`video-editing-skill`](skills/video-editing-skill/) | Turns a raw recording into a finished MP4: picks the best takes, cuts repeats, fillers and dead air, tightens the joins, levels the audio, and writes captions and chapters |
| [`pick-thumbnail-frame`](skills/pick-thumbnail-frame/) | Picks a real frame of the speaker looking into the camera to use as a thumbnail |
| [`wowclip`](skills/wowclip/) | Cuts captioned vertical reels from a finished video, with a steady frame and room for the speaker to move. |

## Usage

Ask your agent: "edit walkthrough.mp4" or "pick a thumbnail from walkthrough.mp4".

To cut reels, ask “Use WowClip to make three captioned shorts from walkthrough.mp4.”

## Credits

The long-form editing skill is based on [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill) by Frank Heijdenrijk (MIT). Poppins font under the SIL Open Font License.

WowClip was created by **partyfly and the WowClip contributors**. This project adapts its portrait framing for steady talking-head reels. [Original WowClip repository](https://github.com/partyfly/wowclip) · [WowClip MIT license](skills/wowclip/LICENSE)

## License

MIT. See [`LICENSE`](LICENSE).
