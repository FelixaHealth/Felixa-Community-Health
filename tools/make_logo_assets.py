"""Makes every logo and icon of the app from one picture: docs/brand/felixa-phantom-logo.png (the frog on black, with the name).  Run:  python3 tools/make_logo_assets.py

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
SQUARE = (235, -38, 1335, 1062)               # the ring, the frog and the whole name with room around them (black is added above and below), in the 1536 x 1024 picture


def key_black(im, size):
    """The picture with black taken out as transparency: alpha is the brightest channel, the colour is divided by it (light on a dark page keeps its glow)."""
    im = im.convert('RGB').resize(size, Image.LANCZOS)
    px = im.load()
    out = Image.new('RGBA', size)
    op = out.load()
    for y in range(size[1]):
        for x in range(size[0]):
            r, g, b = px[x, y]
            a = max(r, g, b)
            if a < 6:
                op[x, y] = (0, 0, 0, 0)
            else:
                op[x, y] = (min(255, r * 255 // a), min(255, g * 255 // a), min(255, b * 255 // a), a)
    return out


def main():
    full = Image.open(SRC).convert('RGB')
    square = full.crop(SQUARE)
    key_black(full, (780, 520)).save(S / 'logo_side.png', optimize=True)
    full.resize((900, 600), Image.LANCZOS).save(S / 'logo_wide.png', optimize=True)
    full.save(S / 'report_cover.png', optimize=True)
    square.resize((360, 360), Image.LANCZOS).save(S / 'logo_stacked.png', optimize=True)
    square.resize((1024, 1024), Image.LANCZOS).save(S / 'felixa_logo.png', optimize=True)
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
