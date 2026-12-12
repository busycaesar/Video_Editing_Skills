# Editing rules

What `scripts/cut_reel.py` does and why. It is the `edit-raw-video` renderer with reel output;
the reel-specific behaviour comes first, then the shared rules.

## Reel output

- **Ranges.** Only words inside `ranges` are kept; the gaps between ranges are removed like any
  other cut, with the usual short beat at the join. Ranges play in source order.
- **Framing per piece.** Kept pieces are split where a `screen` span starts or ends.
  - Stacked screen pieces (`screen_cam` set): `screen_focus` is cropped from the frame and
    scaled to 1080 px wide at the bottom of the 0-1448 area. The webcam overlay, cropped around
    `screen_cam_face_y`, fills the rest above it. Any part of the overlay inside the focus is
    filled with `layout.background`. A focus too tall to leave 480 px for the face stops the
    render.
  - Screen pieces without `screen_cam`: the whole frame is scaled to 1080 px wide, with its top
    edge at `layout.screen_top` (default 26% of the height).
  - Camera pieces: a full-height crop centred on `focus_x`, scaled to fill 1080x1448 at the top.
  - Punch-ins are off by default.
- **Speed.** `setpts` and `atempo` per piece, so picture and voice stay together and pitch is
  kept. Captions, the cut sheet and the reported length are all on the sped-up timeline.
- **Quality.** Pieces are cut near-losslessly (x264 CRF 10). The final pass with captions is
  x264 CRF 16, preset slow, with AAC audio at 192 kb/s. That's about 5 Mb/s for a 1080x1920 reel
  from a 720p source, so the only softness left is the source's own resolution.
- **Length.** The plan and the render warn when the reel reaches `max_seconds` (59 by default);
  the pace warning is at 230 words per minute after speed-up.
- **Captions.** Burned in by default: up to two lines of 24 characters. They sit in a band below
  1448 px that no layout puts a face or a screen in, with their bottom edge at
  `layout.caption_bottom` (87% of the height). They shrink if a line would be wider than 90% of
  the frame. A jump between ranges, or a `caption_breaks` time, always starts a new caption,
  unless its time is in `caption_joins`.
- **Complete thoughts.** The plan warns when a range starts or ends mid-sentence. That means the
  word before or after it has no end punctuation and less than 0.8 s of gap. Transcripts run
  sentences together, so read each warning and decide; don't trust the punctuation alone.
- **Clip edges.** A clip never starts inside a word that was not picked. Clip ends keep their
  natural tail, because transcripts often end a word before its last sound.
- **Files.** `captions.srt` is written too. Chapters are not produced.

Most of the numbers below come from editors' and tool makers' published practice rather than a
platform standard; they are defaults to adjust, not laws.

## Styles

| | smooth (default) | youtube | tight | podcast |
|---|---|---|---|---|
| Pauses shortened when longer than | 0.30 s | 0.50 s | 0.30 s | 0.80 s |
| Beat kept mid-sentence | 0.12 s | 0.30 s | 0.22 s | 0.40 s |
| Beat kept after a sentence | 0.16 s | 0.45 s | 0.25 s | 0.60 s |
| Beat kept at a long gap or card | 0.22 s | 0.90 s | 0.50 s | 1.00 s |
| Smallest pause worth cutting | 0.12 s | 0.40 s | 0.25 s | 0.60 s |
| Punch-in | off | 1.10x | 1.15x | off |
| Loudness | -14 LUFS | -14 LUFS | -14 LUFS | -16 LUFS |

A cut that saves less than the smallest pause worth cutting is skipped: every cut in a
continuous shot is a visible jump, and a dozen tiny ones save a few seconds while making the
video look nervous. Removed fillers, stutters and retakes are always cut.

The report separates time removed from inside the talking from time removed in long gaps,
cards, the opening and the ending, so a 20% headline isn't mostly a deleted end slate. It also
shows the pace in words per minute; over 190 is flagged as rushed, and removing more than 45%
of a video usually means something went that shouldn't have.

The smooth preset also checks the combined quiet handles after all planned removals and keeps about 0.10 s across each join when the audio allows it. Protected footage and edits with voiced_gaps disabled bypass that tightening.

## Where a cut goes

- **By ear, not only by the transcript.** Transcribers often put a word's end 50 to 150 ms
  early. Every cut-out point moves forward until the audio has been quiet (the room's noise
  floor plus 6 dB) for 30 ms, up to 250 ms; every cut-in point moves back the same way, up to
  200 ms, and never closer than 100 ms before the word. Edges never move into a word.
- **By eye.** Black frames and shot changes are detected once. A title card inside a removed
  gap goes entirely; a shot change within half a second of a kept edge moves the edge past it,
  so no stray frames of a card or another angle flash by.
- **On the frame grid.** Every edge is rounded to a whole frame, and pieces are cut and joined
  in one filter pass per group, so picture and sound stay in sync over hundreds of cuts. The
  script checks the final durations and warns if they differ by more than a frame.
- **No flicker.** A kept piece under 0.4 s joins a touching neighbour; it never pulls back
  something that was removed.
- **4 ms fades** at each cut keep it from clicking without dipping the room tone.

## Fillers

- **Always cut:** um, uh, uhm, umm, er, erm, ah, hmm. Only with a small gap on at least one side;
  a filler fused to both neighbours would take part of them with it. "Mm hmm" (agreement) stays.
- **Opt-in** (`extra_fillers`): "like", "so", "you know", "basically", "actually", "kind of".
  These carry meaning often enough that cutting them by default changes sentences. Single words
  are cut only next to a comma; phrases always.
- **Transcripts drop fillers.** Whisper-family models leave out most "um"s unless the prompt
  contains some, so `transcribe.py` prompts with them. Sounds still missing from the transcript
  are found in the audio between words.

## Stutters and retakes

The pattern matcher favors the later attempt for local restarts. Compare full takes visually and editorially as described in SKILL.md.

- **Stutter:** the same word twice in a row with under 0.25 s between and no comma ("we we
  built"), or the same two words twice ("it's the it's the"). Words people repeat on purpose
  are never touched: very, really, that, had, is, no, yeah, so, bye, well.
- **Retake cue:** "let me say that again", "let me start over", "let me try that again",
  "scratch that", "take two". The cue goes; the sentence before it goes too only when the next
  sentence repeats at least half of its words.
- **Restart:** an unfinished fragment (no end punctuation, 8 words or fewer) followed by a
  sentence that opens with the same words goes. Two **finished** sentences that open the same
  way ("It was great. It was fun.") are never cut automatically; they're listed in the plan as
  possible retakes for editorial review before rendering.

## Punch-ins (camera parts only, off by default)

Switching between the full frame and a slight punch-in makes a jump cut read as an edit. The
script switches at every cut that removed a second or more, and otherwise only after 4 seconds
(2.5 in tight) on the same framing; never at a cut onto a new camera shot, which already
changes the picture. Hard cuts, eyes kept level, capped at 1.2x. On sources under 1080p keep it
at 1.1x or turn it off.

## Audio

1. Gain to about -20 LUFS (quiet recordings first come up to a working level).
2. `highpass` at 80 Hz.
3. `afftdn` noise reduction with its floor set from the measured room noise; skipped when the
   room is already quiet (under -60 dB), so quiet word endings aren't eaten.
4. `acompressor` 3:1 from -24 dB, 5 ms attack, 120 ms release.
5. `alimiter`, set so peaks end at -2 dB after the final gain (headroom for the AAC encoder).
6. One clean gain to -14 LUFS, measured on the processed audio. Linear: no pumping.

All of these filters exist in every common ffmpeg build. -14 LUFS is the level YouTube and the
short-form apps are widely measured to play at.

## Captions

- **`captions.srt` every time**, for uploading in YouTube Studio: at most 2 lines of 42
  characters, 1 to 7 seconds each, captions left up long enough to read, gaps under 0.3 s
  closed, two frames between captions. Lines don't break after a small word or inside a name.
- **Burned in** (`"burn": true`, on by default for reels): white bold text with an outline of
  8% of the font size and a soft shadow, centred, 4% of the frame height. Not together with an
  uploaded SRT on the same video.
- **Names:** pass them to `transcribe.py --terms` and fix the rest with `"replace"`.
