#!/usr/bin/env python3
"""Save a readable snapshot of a linked page. Usage: snapshot_page.py <slug>=<url> ...
Output: snapshots/<slug>.md (title, URL, fetch date, rendered text) and snapshots/media/<slug>-hero.jpg
(1440x900 screenshot). Renders JS pages with headless Chrome. Needs playwright + pillow."""
import sys, re, os, datetime
from playwright.sync_api import sync_playwright
from PIL import Image
S=os.path.join(os.path.dirname(__file__),'..','snapshots')+'/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    for a in sys.argv[1:]:
        slug,url=a.split('=',1); pg=b.new_page(viewport={'width':1440,'height':900})
        try:
            pg.goto(url,wait_until='domcontentloaded',timeout=40000); pg.wait_for_timeout(5000)
            title,txt,final=pg.title(),pg.inner_text('body'),pg.url
            pg.screenshot(path=f'/tmp/{slug}.png')
            Image.open(f'/tmp/{slug}.png').convert('RGB').save(S+f'media/{slug}-hero.jpg',quality=82,optimize=True)
            day=datetime.date.today().isoformat()
            open(S+slug+'.md','w').write(f'# {title or slug}\n\n- Source URL: {url}\n- Final URL: {final}\n- Fetched: {day} (IST)\n- Rendered screenshot: [media/{slug}-hero.jpg](media/{slug}-hero.jpg)\n\n---\n\n{re.sub(chr(10)+"{3,}",chr(10)*2,txt)}\n')
            print('ok',slug)
        except Exception as e: print('FAILED',slug,url,e)
        pg.close()
    b.close()
