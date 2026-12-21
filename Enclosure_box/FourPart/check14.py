from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',headless=True)
 p=b.new_page()
 p.on('pageerror',lambda e: print(e))
 p.goto(Path('../Peeling.html').resolve().as_uri())
 print(p.evaluate("Array.from(document.querySelectorAll('input[type=color]'),e=>e.value)"))
 p.evaluate("""()=>{document.body.innerHTML='<div style="width:860px;background:#ddd">'+document.querySelector('#face').outerHTML+document.querySelector('#rear').outerHTML+'</div>';document.querySelectorAll('svg').forEach(t=>t.style='width:860px;height:auto;display:block')}""")
 p.locator('body>div').first.screenshot(path='Rev14/preview.png')
 b.close()
