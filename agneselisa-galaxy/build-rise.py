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
# Rise's Code block sizes its frame to the page's own height, so give the page a fixed
# height and anchor every layer to the page instead of the window.
fit = "html,body{height:100%;margin:0}"
assert fit in html and html.count('position:fixed') >= 9
html = html.replace(fit, "html{overflow:hidden}html,body{margin:0}body{position:relative;height:640px;overflow:hidden}@media(max-width:760px){body{height:720px}}")
html = html.replace('position:fixed', 'position:absolute')
html = html.replace(cdn, '<script>' + three + '</script>').replace('src="portrait.png"', f'src="{portrait}"')
out = here / 'rise/agneselisa-galaxy-rise.html'; out.write_text(html)
print(out, f'{out.stat().st_size/1024:.0f} KB')
wo = here / 'rise/storyline-web-object'; wo.mkdir(exist_ok=True); (wo / 'index.html').write_text(html)
print(wo / 'index.html')
