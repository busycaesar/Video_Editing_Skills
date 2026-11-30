---
name: pick-thumbnail-frame
description: Pick a single real frame from a video for a thumbnail when the user wants a flattering still of the speaker looking into the camera. Preserve the original framing and export the chosen image.
---

# Pick a thumbnail frame

Use the video the user identifies. If the conversation includes an edit and its original, look in the edit first. When both are available, the original can supply the same moment at better quality. Report the timestamp against the file actually used.

## Choose the expression

- Scan the full-camera sections first. Greetings, the instant after a joke, pauses between sentences, and the sign-off often contain a settled expression. A good timestamp in the transcript is only a place to look.
- Compare nearby frames in a private contact sheet. Sample a promising second several times. Check the eyes at full size: a head facing forward can still have eyes looking at a monitor. Favor clear eye contact, open eyes, a relaxed brow, and a natural smile. A slight smile toward the lens is a better fit for this request than a broad smile looking away. Reject blinks, motion blur, and awkward mid-syllable mouth shapes.
- Inspect each finalist as a whole image at thumbnail size. Choose one frame where the face reads clearly in the original composition. If the recording contains no direct-to-camera moment, deliver the closest natural glance and say so.

## Export the frame

Use the original field of view, aspect ratio, and dimensions unless the user requests a different composition. A magnified view can help inspect eye direction; export from the video itself. Leave facial features, background, and color as recorded.

For example, with a chosen timestamp in seconds and a fresh output filename:

```sh
ffmpeg -v error -ss "$timestamp" -i "$video" -map 0:v:0 -frames:v 1 -update 1 "$thumbnail_png"
```

Open the exported image and verify the expression and full framing. Return one directly viewable still with a download link. Keep contact sheets and runners-up in the working directory.
