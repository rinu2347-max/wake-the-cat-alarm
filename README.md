# World's Worst Alarm Clock: Wake the Cat

[![make.fun](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/rinu2347-max/wake-the-cat-alarm/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/rinu2347-max/wake-the-cat-alarm/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

A giant old-fashioned twin-bell alarm clock rings violently at exactly 5 a.m. beside the bed, motion arcs flying off its golden bells. On the pillow, a fat orange cat sits bolt upright — eyes huge, fur puffed, tail straight up — rudely ripped out of sleep as dawn breaks blue and orange through the window. Its empty food bowl lies overturned on the rug below, kibble scattered: the world's worst alarm clock has done its job.

The image is drawn entirely in code with PIL (`draw.py`, supersampled at 2048×2048 and downscaled to 1024×1024) — no text, numbers, logos, or watermarks anywhere in the picture.

## Run

```bash
python3 main.py
```

This copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, or to `/output/entry.png` when the variable is not set, after validating the PNG signature.

To regenerate the artwork itself (requires Pillow):

```bash
python3 draw.py
```

## Verify

The final image must be exactly 1024×1024 and no larger than 1 MiB
(1,048,576 bytes), with no text in the picture. Check both after any
regeneration:

```bash
python3 -c "from PIL import Image; import os; im = Image.open('entry.png'); print(im.size, os.path.getsize('entry.png'))"
# expected: (1024, 1024) and a byte count <= 1048576
```

`draw.py` prints the same information itself, e.g.
`.../entry.png 1024x1024 392943 bytes`. To verify the copy step without
touching the default output location, point it at a scratch directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/alarm-test python3 main.py
# expected: wrote /tmp/alarm-test/entry.png (<size> bytes)
```

## Troubleshooting

- **Output not where you expected:** `main.py` writes to
  `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set, otherwise to
  `/output/entry.png`. It prints the exact destination path and byte
  size on success — trust that line over assumptions about the folder.
- **`error: ... is not a valid PNG`:** the `entry.png` next to `main.py`
  is missing its PNG signature (truncated or overwritten). Regenerate it
  with `python3 draw.py` and re-run.
- **`ModuleNotFoundError: No module named 'PIL'`:** that only affects
  regenerating the artwork with `draw.py`, which needs Pillow
  (`pip install Pillow`). `main.py` itself is standard-library only and
  runs without it.
- **Wrong dimensions or file over 1 MiB:** re-run `python3 draw.py`; it
  always renders at 2048×2048 and downscales to 1024×1024 with PNG
  optimization, so a fresh render should return to spec. Do not upscale
  or re-save the PNG from an image editor, which can change both.
