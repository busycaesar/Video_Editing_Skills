"""Fixed speaker framing shared by the frame preview and MP4 exporter."""


def steady_filter(rect: dict, width: int, height: int) -> str:
    return (
        f"crop=iw*{rect['width']}:ih*{rect['height']}:iw*{rect['x']}:ih*{rect['y']},"
        f"scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=0x11171c,setsar=1"
    )
