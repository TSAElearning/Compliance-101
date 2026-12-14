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
# Strict widescreen 16:9: the galaxy is laid out once on a fixed 1280x720 canvas and
# scaled to the width Rise gives the block, like a slide. It looks identical on every
# device. The block's own height is always 9/16 of its width, so Rise sizes it correctly.
import re
assert html.count('position:fixed') >= 9 and '<body>\n' in html
html = html.replace('position:fixed', 'position:absolute')
html = html.replace('html,body{height:100%;margin:0}', 'html,body{margin:0;height:auto}')
# the canvas never changes size, so turn off the rules that adapt to window width/height
html, n = re.subn(r'@media\((max-(?:width|height)[^{]*)\{', r'@media(max-width:0px) and (\1{', html)
assert n >= 7, n
html = html.replace('innerWidth<760?7.5:6.2', 'canvas.clientWidth<760?7.5:6.2')
html = html.replace('</style>',
  '#stage{position:relative;display:block;width:100%;height:56.25vw;aspect-ratio:16/9;overflow:hidden;background:var(--bg)}'
  '#cv{position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden;transform-origin:0 0;transform:translate(var(--x,0px),var(--y,0px)) scale(var(--s,1))}'
  'body{overflow:visible!important}'
  '#dock nav{gap:6px;flex-wrap:nowrap}.chip{padding:7px 11px;font-size:13.5px;gap:7px}#hint{display:none}</style>', 1)
html = html.replace('<style>', '<style>\n/* WIDESCREEN 16:9 FOR RISE: designed at 1280x720 and scaled to fit the block width on every device */\n', 1)
html = html.replace('<body>\n', '<body>\n<div id="stage"><div id="cv">\n', 1)
fit = ('<script>{const st=document.getElementById("stage");'
       # Fit the 1280x720 canvas inside whatever area is visible: the block's width, and the
       # frame's height if Rise gives the block a fixed height (then it letterboxes, centered).
       'const fitStage=()=>{const w=st.clientWidth,h=Math.min(st.clientHeight,innerHeight||st.clientHeight),'
       's=Math.min(w/1280,h/720);st.style.setProperty("--s",s);'
       'st.style.setProperty("--x",(w-1280*s)/2+"px");st.style.setProperty("--y",(h-720*s)/2+"px")};'
       'const stageRO=new ResizeObserver(fitStage);stageRO.observe(st);addEventListener("resize",fitStage);fitStage();}</script>\n')
html = html.replace(cdn, '</div></div>\n' + fit + cdn, 1)
html = html.replace(cdn, '<script>' + three + '</script>').replace('src="portrait.png"', f'src="{portrait}"')
out = here / 'rise/agneselisa-galaxy-rise.html'; out.write_text(html)
print(out, f'{out.stat().st_size/1024:.0f} KB')
wo = here / 'rise/storyline-web-object'; wo.mkdir(exist_ok=True); (wo / 'index.html').write_text(html)
print(wo / 'index.html')
