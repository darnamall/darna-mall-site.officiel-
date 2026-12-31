from PIL import Image
from pathlib import Path
import sys

source = Path(sys.argv[1])
image = Image.open(source).convert("RGBA")
alpha = image.getchannel("A")
bbox = alpha.getbbox()
if bbox:
    image = image.crop(bbox)
width, height = image.size
side = min(width, height)
left = (width - side) // 2
top = (height - side) // 2
image = image.crop((left, top, left + side, top + side))
for size, name in [
    (48, "favicon-48.png"),
    (96, "favicon-96.png"),
    (144, "favicon-144.png"),
    (180, "apple-touch-icon.png"),
]:
    image.resize((size, size), Image.Resampling.LANCZOS).save(name, format="PNG", optimize=True)
image.resize((48, 48), Image.Resampling.LANCZOS).save(
    "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)]
)
print("Generated favicon-48.png, favicon-96.png, favicon-144.png, apple-touch-icon.png and favicon.ico")
