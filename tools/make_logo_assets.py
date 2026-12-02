"""Makes every logo and icon of the app from one picture: docs/brand/felixa-phantom-logo.png (the frog and the name on black).  Run:  python3 tools/make_logo_assets.py

* static/logo_side.png      the logo for the dark side menu: the black taken out, so the glow sits on the menu colour (light on dark only: never use it on a light page)
* static/logo_wide.png      the whole picture on black (the public /logo.png)
* static/logo_stacked.png   the square crop on black: the welcome page and the cover of the PDF report
* static/report_cover.png   the whole picture, for the cover of the PDF report
* static/felixa_logo.png, icon-192/512 and the maskable icons, apple-touch-icon, favicons and the Mac app icons: the square crop
"""
import base64
import io
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'docs' / 'brand' / 'felixa-phantom-logo.png'
S = ROOT / 'static'


def content_box(im, threshold=40):
    """The box that holds the picture (everything that is not the black around it)."""
    return im.convert('L').point(lambda v: 255 if v > threshold else 0).getbbox()


def around(im, box, aspect, margin):
    """A crop with the given width / height, centred on `box` with `margin` (a share of the longer side) around it; black is added where the crop goes past the picture."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cw, ch = w * (1 + 2 * margin), h * (1 + 2 * margin)
    if cw / ch < aspect:
        cw = ch * aspect
    else:
        ch = cw / aspect
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return im.crop((round(cx - cw / 2), round(cy - ch / 2), round(cx + cw / 2), round(cy + ch / 2)))


def key_black(im, size, text_from=None):
    """The picture with the black around it taken out as transparency, for the dark side menu.
    Above `text_from` (the frog) only the black that touches the edge goes, so the dark parts of the frog (its eyes) stay solid; from there down (the name) every dark pixel goes, which also
    clears the inside of the letters. The edge is feathered by a pixel."""
    from collections import deque
    from PIL import ImageFilter
    im = im.convert('RGB')
    w, h = im.size
    px = im.load()
    dark = lambda x, y: max(px[x, y]) < 34                        # noqa: E731
    cut = h if text_from is None else text_from
    gone = bytearray(w * h)
    queue = deque()
    for x in range(w):
        for y in (0, cut - 1):
            if dark(x, y) and not gone[y * w + x]:
                gone[y * w + x] = 1; queue.append((x, y))
    for y in range(cut):
        for x in (0, w - 1):
            if dark(x, y) and not gone[y * w + x]:
                gone[y * w + x] = 1; queue.append((x, y))
    while queue:
        x, y = queue.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < cut and not gone[ny * w + nx] and dark(nx, ny):
                gone[ny * w + nx] = 1; queue.append((nx, ny))
    alpha = Image.new('L', (w, h), 255)
    ap = alpha.load()
    for y in range(h):
        for x in range(w):
            if y >= cut:
                ap[x, y] = min(255, max(px[x, y]) * 6) if max(px[x, y]) < 42 else 255      # the name: dark goes, a soft edge in between
            elif gone[y * w + x]:
                ap[x, y] = 0
    alpha = alpha.filter(ImageFilter.GaussianBlur(0.9))
    out = im.convert('RGBA')
    out.putalpha(alpha)
    return out.resize(size, Image.LANCZOS)


def main():
    full = Image.open(SRC).convert('RGB')
    box = content_box(full)
    tight = full.crop(box)                                          # the side menu: no black around it (the name starts at row 725 of the picture)
    wide = around(full, box, 3 / 2, 0.06)                           # the public logo and the cover of the PDF report: 3 to 2 on black
    square = around(full, box, 1, 0.07)                             # the icons and the welcome page: a square on black
    side = key_black(tight, (780, round(780 * tight.height / tight.width)), text_from=725 - box[1])
    side.save(S / 'logo_side.png', optimize=True)
    wide.resize((900, 600), Image.LANCZOS).save(S / 'logo_wide.png', optimize=True)
    wide.resize((1200, 800), Image.LANCZOS).save(S / 'report_cover.png', optimize=True)
    square.resize((360, 360), Image.LANCZOS).save(S / 'logo_stacked.png', optimize=True)
    square.resize((1024, 1024), Image.LANCZOS).save(S / 'felixa_logo.png', optimize=True)
    print('side menu logo', side.size)
    for name, px in (('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180), ('favicon-48.png', 48), ('favicon-32.png', 32)):
        square.resize((px, px), Image.LANCZOS).save(S / name, optimize=True)
    for px in (512, 192):                                    # maskable: the phone cuts the icon to a circle or a rounded square, so the picture sits inside the middle 72 per cent
        canvas = Image.new('RGB', (px, px), (0, 0, 0))
        inner = int(px * 0.72)
        canvas.paste(square.resize((inner, inner), Image.LANCZOS), ((px - inner) // 2, (px - inner) // 2))
        canvas.save(S / f'icon-maskable-{px}.png', optimize=True)
    square.resize((48, 48), Image.LANCZOS).save(S / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    small = io.BytesIO()
    square.resize((128, 128), Image.LANCZOS).save(small, 'PNG', optimize=True)
    (S / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><image width="128" height="128" href="data:image/png;base64,' + base64.b64encode(small.getvalue()).decode() + '"/></svg>')
    icon = square.resize((1024, 1024), Image.LANCZOS).convert('RGBA')
    for app in ('Felixa.app', 'Stop Felixa.app', 'Felixa Always On.app', 'Felixa on Phone.app'):
        target = ROOT / app / 'Contents' / 'Resources' / 'felixa.icns'
        if target.parent.exists():
            icon.save(target, format='ICNS')
    print('logo assets written')


if __name__ == '__main__':
    main()
