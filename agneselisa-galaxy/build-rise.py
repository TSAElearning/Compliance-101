"""Builds rise/agneselisa-galaxy-rise.html: one self-contained file for Articulate Rise.
Inlines Three.js (vendor/three-r128.min.js) and the portrait, so it needs no CDN or extra files.
Run: python3 build-rise.py"""
import base64, io, pathlib
from PIL import Image
here = pathlib.Path(__file__).parent
html = (here / 'index.html').read_text()
three = (here / 'vendor/three-r128.min.js').read_text().replace('</script', '<\\/script')
im = Image.open(here / 'portrait.png').convert('RGBA'); im.thumbnail((300, 320))
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=82)
portrait = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
cdn = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>'
assert cdn in html and 'src="portrait.png"' in html
# Rise's Code block sizes its frame from the page's content. Wrap everything in one
# in-flow box with a real height (16:9 via --rise-ratio, set at the top of the file) and anchor every layer
# to that box, so any way of measuring the page gives the full height.
assert html.count('position:fixed') >= 9 and '<body>\n' in html
html = html.replace('position:fixed', 'position:absolute')
html = html.replace('html,body{height:100%;margin:0}', 'html,body{margin:0;height:auto}')
html = html.replace('</style>', '#stage{position:relative;display:block;width:100%;aspect-ratio:var(--rise-ratio);overflow:hidden;background:var(--bg)}'
                    '@media(max-width:760px){#stage{aspect-ratio:auto;height:var(--rise-h-phone)}}body{overflow:visible!important}</style>', 1)
# One easy place to change the block shape in Rise.
html = html.replace('<style>', '<style>\n/* BLOCK SHAPE IN RISE: widescreen 16:9 (try 4/3 for taller). Phones, under 760px wide, use the fixed height instead. */\n'
                    ':root{--rise-ratio:16/9;--rise-h-phone:880px}\n', 1)
html = html.replace('<body>\n', '<body>\n<div id="stage">\n', 1)
html = html.replace(cdn, '</div>\n' + cdn, 1)
html = html.replace(cdn, '<script>' + three + '</script>').replace('src="portrait.png"', f'src="{portrait}"')
out = here / 'rise/agneselisa-galaxy-rise.html'; out.write_text(html)
print(out, f'{out.stat().st_size/1024:.0f} KB')
wo = here / 'rise/storyline-web-object'; wo.mkdir(exist_ok=True); (wo / 'index.html').write_text(html)
print(wo / 'index.html')
