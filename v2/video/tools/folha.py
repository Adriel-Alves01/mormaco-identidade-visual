import sys, glob, os
from PIL import Image, ImageDraw
d = max(glob.glob('.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)
fs = sorted(glob.glob(d + 'frame-*.png'))
W, H = 640, 360; c = 3; r = (len(fs) + c - 1) // c
sh = Image.new('RGB', (W * c, H * r), 'black')
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((W, H)); ImageDraw.Draw(im).text((8, 8), os.path.basename(f), fill='magenta'); sh.paste(im, ((i % c) * W, (i // c) * H))
sh.save(sys.argv[1]); print(len(fs))
