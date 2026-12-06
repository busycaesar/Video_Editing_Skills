---
name: pick-thumbnail-frame
description: Select and export real stills of the speaker from a video for a thumbnail. Favor direct camera eye contact, naturally open eyes, and a relaxed closed mouth. Use for frame selection. Finished thumbnail design is handled by create-thumbnail using the supplied still.
---

# Pick a thumbnail frame

Use the requested cut or recording. If both the edit and its source are available, scan the edit first. Use the original for the same moment when it offers better quality, or search its unused footage for a better still if the request allows it. Give the timestamp for the file actually used and identify that file.

## Choose the expression

- Start with full-camera sections. Look at settled moments before speech, between sentences, after a joke, and after the sign-off. Sample several frames around each promising moment. A transcript can help find pauses.
- Compare full-size crops of both eyes and the mouth. Favor a neutral, relaxed expression with a closed mouth or a subtle closed-mouth smile, both eyes naturally open, and direct lens contact. Check pupil direction and nearby frames for a blink in progress. A forward-facing head can still be looking at a monitor. Reject half-closed lids, motion blur, and visible mid-speech mouth shapes when the user wants a settled expression.
- When the user rejects a frame for sleepy eyes, an off-camera gaze, or a speaking expression, search different moments using that feedback. If no frame satisfies the requested combination, say which criterion each offered frame misses. Describe near-lens gaze accurately.
- Inspect the finalists at thumbnail size with their original framing. Return one strong choice by default. When asked for more, return the requested number of distinct moments with separate timestamps and PNGs. Prefer visibly different expressions or poses over neighboring frames that look alike.

## Export the still

Export a PNG directly from the source at its native aspect ratio and dimensions. Keep the original field of view and facial features. When the user requests higher resolution than the recording provides, also export a proportionally upscaled PNG and label it as an upscale. Keep the native PNG available. Use conventional resampling and preserve the eyes, mouth, and expression.

```sh
ffmpeg -v error -ss "$timestamp" -i "$video" -map 0:v:0 -frames:v 1 -update 1 "$thumbnail_png"
```

Open the exported still and verify the timing, expression, sharpness, framing, and dimensions. Show the selected stills and provide the file links. Keep working contact sheets in the working directory. Hand off the exact still the user chooses for any subsequent thumbnail design.
