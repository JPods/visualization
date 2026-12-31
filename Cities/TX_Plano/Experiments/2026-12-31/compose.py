from PIL import Image
from pathlib import Path
import base64, xml.etree.ElementTree as ET
p=Path(__file__).resolve().parent
w,h=1400,850
bg=p/'Plano_background.jpg'; fg=p/'Plano_infrastructure.png'; out=p/'Plano_6m_composite.png'
a=Image.open(bg).convert('RGBA'); b=Image.open(fg).convert('RGBA'); assert a.size==b.size==(w,h)
Image.alpha_composite(a,b).convert('RGB').save(out)
def uri(f,mime):return f'data:{mime};base64,'+base64.b64encode(f.read_bytes()).decode('ascii')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>Legacy West, Plano — six-meter conceptual JPods rendering</title><desc>Locked, separately editable raster layers. Geometric source is Plano_6m.blend and render_plano.py. Camera and route parameters are approximate, calibrated against approved median base locations. Not a surveyed photograph or certification.</desc>
<g id="site-background"><image x="0" y="0" width="{w}" height="{h}" xlink:href="{uri(bg,'image/jpeg')}"/></g>
<g id="locked-3d-infrastructure"><image x="0" y="0" width="{w}" height="{h}" xlink:href="{uri(fg,'image/png')}"/></g></svg>'''
(p/'Plano_6m_composite.svg').write_text(svg)
ET.parse(p/'Plano_6m_composite.svg')
