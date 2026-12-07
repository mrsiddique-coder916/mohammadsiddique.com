"""Make smaller copies of blog photos for the preview tiles (600, 900 and 1200 pixels wide)."""
import os
from PIL import Image

SRC = 'assets/photos/blog'
SIZES = (600, 900, 1200)


def make():
    made = 0
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.webp'):
            continue
        src = os.path.join(SRC, name)
        for w in SIZES:
            out_dir = os.path.join(SRC, f'w{w}')
            os.makedirs(out_dir, exist_ok=True)
            out = os.path.join(out_dir, name)
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
                continue
            im = Image.open(src).convert('RGB')
            h = round(w * im.height / im.width)
            im.resize((w, h), Image.LANCZOS).save(out, 'WEBP', quality=72, method=6)
            made += 1
    return made


if __name__ == '__main__':
    print('thumbnails made:', make())
