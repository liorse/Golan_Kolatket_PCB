from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',headless=True)
 p=b.new_page()
 p.goto(Path('../Peeling.html').resolve().as_uri())
 data=p.evaluate("""async()=>{const im=new Image();im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="8560" height="4800" viewBox="0 0 214 120">'+frontArt+'</svg>'); await im.decode();let c=document.createElement('canvas');c.width=8560;c.height=4800;c.getContext('2d').drawImage(im,0,0);return c.toDataURL().split(',')[1]}""")
 Path('artwork.png').write_bytes(base64.b64decode(data))
 b.close()
