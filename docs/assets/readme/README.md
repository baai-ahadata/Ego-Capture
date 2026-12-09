# README assets

Images used by the top-level `README.md`. Full-resolution originals stay in
[`docs/assets/assembly`](../assembly).

| File | Size | Source |
|---|---|---|
| `hero.jpg` | 1600×582 | Both assembled shells, flattened on white, 940×470 each, 32 px gap |
| `build-2x2.jpg` | 1212×912 | `square-1`, `square-2`, `square-3` and the assembled 1116 shell, 600×450 cells |
| `capture-demo.gif` | 360×708, 10 s | Screen recording 00:36–00:46, top 140 px and status bar cropped, 10 fps, 128 colours |
| `target.jpg` | 760×1075 | AprilGrid A4 PDF, page 1 at 110 dpi, 4% margin trimmed |

The GIF is a screen recording of the app, not the headband's own video. It was
made from `capture-source.mp4`:

```bash
ffmpeg -ss 36 -t 10 -i capture-source.mp4 \
  -vf "crop=580:1140:0:140,scale=360:-1:flags=lanczos,fps=10,split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3" \
  -loop 0 capture-demo.gif
```

Still images are 4:3 cells on white, JPEG quality 85–88. Keep the files under a
few hundred kilobytes; replace them instead of adding new versions.
