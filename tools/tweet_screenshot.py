#!/usr/bin/env python3
"""Screenshot tweets via the X embed. Usage: tweet_screenshot.py <handle>:<id> ...
Output: examples/media/<handle>-<id>-tweet.png (2x, palette-quantised to <=600 KB).
Needs: pip install playwright pillow (venv), and Google Chrome at /usr/bin/google-chrome
(or change executable_path). If the embed fails, the card must say the image was rendered
from API data, not an X screenshot (see README, "Tweet screenshots")."""
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image
OUT=os.path.join(os.path.dirname(__file__),'..','examples','media')
def compress(path):
    im=Image.open(path).convert('RGB'); w=im.width
    for width in (w,960,820):
        i2=im if width==w else im.resize((width,int(im.height*width/w)),Image.LANCZOS)
        for n in (256,128,64):
            i2.quantize(n,method=Image.MEDIANCUT,dither=Image.FLOYDSTEINBERG).save(path,optimize=True)
            if os.path.getsize(path)<=600_000: return
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    for arg in sys.argv[1:]:
        handle,i=arg.split(':')
        ctx=b.new_context(device_scale_factor=2,viewport={'width':700,'height':1200}); pg=ctx.new_page()
        try:
            pg.goto(f'https://platform.twitter.com/embed/Tweet.html?id={i}&theme=light',wait_until='networkidle',timeout=30000)
            pg.wait_for_timeout(2500)
            el=pg.query_selector('article')
            if el is None: raise RuntimeError('no tweet element: '+pg.inner_text('body')[:120])
            out=os.path.join(OUT,f'{handle}-{i}-tweet.png'); el.screenshot(path=out); compress(out)
            print('embed ok',out,os.path.getsize(out))
        except Exception as e:
            print('EMBED FAILED',handle,i,e,'-> render the HTML fallback and mark the card')
        ctx.close()
    b.close()
