#!/usr/bin/env python3
"""Check Reels against Instagram's on-screen UI (owner, Nov 30 2026: content too close
to the edges gets covered by Instagram's buttons/caption).

Instagram Reel safe zone on 1080x1920 (from a real iPhone screenshot of our Reel):
  top     0-200   status bar + Reels header
  right   x>=940 for y 860-1600: like / comment / share / save buttons
  bottom  y>=1500: username, audio line, caption, progress bar, tab bar
Keep every word and important graphic inside x 60-940, y 210-1490.

usage: python3 scripts/safe_zone_check.py out.jpg video1.mp4 [video2.mp4 ...]
Writes a contact sheet: 3 frames per video (early, middle, last) with the
covered zones shaded red. LOOK at it: no text may sit in the red."""
import sys, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont
ZONES = [(0, 0, 1080, 200), (940, 860, 1080, 1600), (0, 1500, 1080, 1920)]
out, vids = sys.argv[1], sys.argv[2:]
tw, th = 270, 480
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
sheet = Image.new('RGB', (3 * (tw + 8) + 8, len(vids) * (th + 30) + 8), 'white')
d = ImageDraw.Draw(sheet)
tmp = tempfile.mkdtemp()
for r, v in enumerate(vids):
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v]).decode())
    d.text((8, r * (th + 30) + 8), os.path.basename(v), fill='black', font=f)
    for c, frac in enumerate((0.3, 0.65, 0.97)):
        p = os.path.join(tmp, f'{r}_{c}.png')
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{dur * frac:.2f}', '-i', v, '-frames:v', '1',
                        '-vf', 'scale=1080:1920', p], check=True)
        im = Image.open(p).convert('RGBA')
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for z in ZONES:
            od.rectangle(z, fill=(255, 0, 0, 70), outline=(255, 0, 0, 255), width=4)
        im = Image.alpha_composite(im, ov).convert('RGB').resize((tw, th))
        sheet.paste(im, (8 + c * (tw + 8), r * (th + 30) + 30))
sheet.save(out, quality=85)
print(out)
