---
name: create-thumbnail
description: Create or revise a finished YouTube thumbnail or Shorts cover from a user-supplied portrait still. Apply a softly blurred topic image, bold white type, and a tight white glow.
---

Use the exact portrait still the user passes in. A source video and an exact timestamp explicitly chosen by the user also identify a supplied frame. If the user asks for a new thumbnail and the portrait still is missing, ask them to provide it. Use `$pick-thumbnail-frame` only when the user separately requests frame selection. For a design revision, reuse the approved portrait unless the user supplies a replacement.

Use the following prompt as the default style. Follow the user's current overrides. Resolve bracketed inputs from the request and available media. Inspect [the approved layout](assets/style-reference.png) for spacing, typography, and glow. Use it only as a style reference. Use the current video's subject, title, and portrait.

# YouTube thumbnail prompt

Create a finished thumbnail for **[VIDEO TOPIC]** using **[SUPPLIED PORTRAIT STILL]** and **[RELEVANT SCREENSHOT OR VIDEO FRAME]**. Use **[SHORT TITLE]** exactly as supplied. If no title is provided, choose one or two specific words that identify the topic. Default to landscape unless I request a Short.

## Composition

Use a pitch-black canvas. Keep the title crisp, the topic image softly out of focus, and the presenter clearly separated from the background.

- **Landscape · 1920 × 1080.** Center the title over the topic image in the left half. Place the presenter on the right, flush with the bottom. Position the face roughly four-fifths of the way across the canvas. Let the right edge clip a little of the presenter’s left shoulder. Keep the entire head, headphones, and visible length of the shirt in frame.
- **Short · 1080 × 1920.** Center the title and topic image in the upper portion. Anchor the presenter at the bottom center. Keep the face and title clear of interface overlays.

## Title and background

Use massive, solid white **Open Sans Bold** or a close match to the supplied Harness reference. Use title case, preserve brand capitalization, and center the lines with tight, comfortable spacing. Split a two-word title across two lines when that improves readability.

Use the actual subject of the video as the backdrop. For a website tour, capture the new landing page with its distinctive header and content. Remove browser chrome, webcam overlays, and unrelated desktop elements. If the topic calls for a diagram, use one that accurately depicts what the video explains.

Place the visual directly behind the title, extending above and below it. Soften the details, dim bright areas, and fade the outer edges into black. Keep the subject recognizable at thumbnail size. Let the image show continuously between words, between lines, and inside letters such as “e” and “d.” Use no black text backing, outline, or opaque shadow.

## Portrait and glow

Build the portrait layer from the supplied still. Preserve the expression and gaze captured in that frame.

- Isolate the original person with a clean transparency mask. Remove the room and chair. Keep hair, facial hair, clothing, accessories, and any foreground microphone. Preserve everything visible down to the source frame’s bottom edge, including partial shirt graphics. Scale the cutout proportionally.
- Composite the real photo as a separate layer. Never regenerate, reshape, smooth, or invent facial details. Preserve identity, skin texture, expression, mouth, and gaze. **Leave both eyes untouched**, including during lighting and sharpening. Use only the normal resizing needed for placement.
- Gently lift harsh shadows under the cap and balance facial brightness. Apply mild sharpening only where it improves real detail. Avoid grain, artificial skin texture, and harsh edges.
- Match the Harness thumbnail’s **tight, luminous white halo**. Follow the silhouette around the head, headphones, and shoulders. Keep the glow brightest immediately outside the cutout and fade quickly into black. At 1920 × 1080, start with the silhouette expanded by 4 px and blurred by about 12 px. Scale proportionally for other sizes. Avoid a hard white stroke or a wide gray haze.

## Check and deliver

Inspect the result at full size and phone size. Check the cutout edges, eye fidelity, title readability, and visibility of the background through the lettering. When revising an approved thumbnail, change only the requested element and save a separate version.

Export the finished thumbnail as a full-resolution PNG. Also save the original full cutout as a transparent PNG without the glow, title, or background. Show the finished preview and link both files.

**Example** — For “Website Redesign,” stack “Website” above “Redesign” over the blurred new homepage. Keep the presenter on the right with the visible yellow shirt graphic reaching the bottom edge.
