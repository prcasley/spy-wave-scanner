"""Convert the PNGs from shots.js to the WebP sizes the sales page expects, then delete the PNGs."""
import glob, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../docs/scorecard/img")
for f in glob.glob(D + "/*.png"):
    im = Image.open(f).convert("RGB")
    w = 1100 if im.height > im.width else 1600
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f[:-4] + ".webp", quality=82, method=6)
    os.remove(f)
    print(os.path.basename(f), w)
