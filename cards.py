#!/usr/bin/env python3
"""복길이 인스타 카드 만들기.  쓰는 법: python3 cards.py spec.json out/   (spec 예시는 example.json, 설명은 README.md)"""
import json, sys, os, functools, threading, http.server
from playwright.sync_api import sync_playwright
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
FD=next(p for p in(os.path.join(H,'node_modules/@expo-google-fonts'),'/home/claude/fonts2/node_modules/@expo-google-fonts') if os.path.isdir(p))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def translate_path(self,p):p=p.split('?')[0];return FD+p[5:] if p.startswith('/_fd/') is False and p.startswith('/@fd') else (FD+'/'+p[5:] if p.startswith('/_fd/') else os.path.join(H,'base',p.lstrip('/') or 'index.html'))
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{sv.server_port}/'
CSS="@font-face{font-family:JF;src:url(/_fd/jua/400Regular/Jua_400Regular.ttf)}@font-face{font-family:NF;font-weight:400;src:url(/_fd/noto-sans-kr/400Regular/NotoSansKR_400Regular.ttf)}@font-face{font-family:NF;font-weight:700;src:url(/_fd/noto-sans-kr/700Bold/NotoSansKR_700Bold.ttf)}"+open(os.path.join(H,'cards.css')).read()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U+'index.html');g.wait_for_timeout(900)
    g.evaluate(open(os.path.join(H,'cards.js')).read(),[CSS,spec]);g.evaluate("document.fonts.ready.then(()=>1)");g.wait_for_timeout(900);bad=g.evaluate("fitAll()");g.wait_for_timeout(200)
    n=0;fs=[]
    for e in g.locator('.c').all():
        n+=1;f=f'{out}/{spec["id"]}-{n}.jpg';e.screenshot(path=f,type='jpeg',quality=92);fs.append(f)
    b.close()
im=Image.new('RGB',(len(fs)*380,470),'#fff')
for i,f in enumerate(fs):x=Image.open(f);x.thumbnail((370,463));im.paste(x,(i*380,3))
im.save(f'{out}/preview.png');print('만든 카드',len(fs),'장');print('넘친 칸:',bad or '없음');print('오류:',er or '없음')
sys.exit(1 if bad or er else 0)
