import base64, http.server, json, pathlib, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
out = pathlib.Path(sys.argv[1]); H = lambda *a, **k: type('Q', (http.server.SimpleHTTPRequestHandler,), {'log_message': lambda *x: None})(*a, directory='.', **k)
srv = socketserver.ThreadingTCPServer(('', 8123), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = pathlib.Path(__file__).with_name('mock.js').read_text(); ok = bad = 0
def check(n, v, x=''):
    global ok, bad; ok += bool(v); bad += not v; print('ok  ' if v else 'FAIL', n, x, flush=True)
IDS = "bundle_mini:44.99 starter:129.99 bundle_hero:219.99 bundle_adv:449.99 bundle_legend:899.99 bundle_god:2199.99 noads:129.99 gems_80:44.99 gems_500:219.99 gems_1200:449.99 gems_2600:899.99 gems_7000:2199.99 gems_15000:4499.99 coins_1000:44.99 coins_6000:219.99 coins_15000:449.99 coins_40000:899.99"
PR = 'window.PRICES=' + json.dumps({a.split(':')[0]: float(a.split(':')[1]) for a in IDS.split()}) + ';'
FALL = "([m,w,k,t])=>{G.wave=w;G.kills=k;G.time=t;G.bestCombo=57;G.score=k*37;G.revived=true;G.hp=0;G.state='dying';G.dieT=0;G.fell=true;CARD.want=true;INTER.minRunSec=1}"
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    def page(w, h, url, mock=True, lang='tr-TR', seed=None):
        c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 900 else 1, has_touch=True, is_mobile=True, locale=lang, accept_downloads=True); pg = c.new_page(); pg.errs = []
        pg.on('pageerror', lambda e: pg.errs.append(str(e)[:300])); pg.on('console', lambda m: pg.errs.append(m.text[:300]) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        if mock: pg.add_init_script(PR + MOCK)
        if seed: pg.add_init_script("if(!localStorage.getItem('%s'))localStorage.setItem('%s',%s)" % (seed[0], seed[0], json.dumps(json.dumps(seed[1]))))
        pg.set_default_timeout(60000); pg.goto('http://localhost:8123/' + url); pg.wait_for_function('typeof G!=="undefined"&&G.state==="menu"'); pg.wait_for_selector('#flixIntro', state='detached'); time.sleep(1.5); return pg
    shot = lambda pg, n: pg.screenshot(path=str(out / (n + '.png')), timeout=120000)
    def tap(pg, sel):
        e = pg.locator(sel).first; e.wait_for(state='visible'); e.evaluate("e=>e.scrollIntoView({block:'nearest'})"); time.sleep(.15); bx = e.bounding_box(); pg.touchscreen.tap(bx['x'] + bx['width'] / 2, bx['y'] + bx['height'] / 2)
    def box(pg, sel): return pg.locator(sel).first.bounding_box()
    # 1. first start
    for w, h, n in ((568, 320, 's'), (932, 430, 'l')):
        pg = page(w, h, 'app/www/index.html?debug'); shot(pg, f'{n}-1-menu'); tap(pg, '#bPlay'); time.sleep(1); shot(pg, f'{n}-2-mod')
        check(n + ' ilk oyuncuya hikaye onerisi', pg.locator('.mode[data-m=story] .first').count() == 1 and pg.locator('.mode .first').count() == 1)
        tap(pg, '.mode[data-m=story]'); time.sleep(.8); shot(pg, f'{n}-3-nasil'); tap(pg, '#bHowOk'); pg.wait_for_selector('#comic.on'); time.sleep(9); tap(pg, '#bComicSkip'); time.sleep(1.5)
        check(n + ' cizgi romandan sonra yuru yazisi', pg.locator('#hint').is_visible()); shot(pg, f'{n}-4-oyun'); check(n + ' hatasiz acilis', not pg.errs, pg.errs[:3]); pg.context.close()
    # 2. result + share for every mode
    for w, h, n in ((568, 320, 's'), (667, 375, 'm'), (932, 430, 'l')):
        for m, wv, k, t in (('endless', 23, 1412, 688), ('story', 17, 846, 402), ('hell', 8, 390, 214), ('boss', 3, 60, 190), ('hunt', 1, 512, 240)):
            if n != 'l' and m not in ('endless', 'hunt'): continue
            pg = page(w, h, 'app/www/index.html?debug'); pg.evaluate("m=>{save.seenHow=1;newRun(m);if(CM.on)comicClose();G.maxHp=G.hp=9999}", m); pg.evaluate("w=>{G.wave=w;const T=['walker','archer','brute','zombie','bot','runner'];for(let i=0;i<46;i++){const a=i*2.4,d=4+i*.16;try{addEnemy(T[i%6],Math.cos(a)*d,Math.sin(a)*d)}catch(e){}}}", wv); time.sleep(3); print('    dusman', pg.evaluate('G.enemies.length+" "+[...new Set(G.enemies.map(e=>e.type))]'))
            if m == 'hunt': pg.evaluate('G.flixGot=31')
            pg.evaluate("()=>{Object.assign(G.weps,{zap:3,rocket:2,sword:2})}"); pg.evaluate(FALL, [m, wv, k, t]); pg.wait_for_selector('#over.on'); time.sleep(.2)
            bx = box(pg, '#bDare'); pg.touchscreen.tap(bx['x'] + 20, bx['y'] + 20); late = not pg.evaluate("scrLocked('over')"); time.sleep(.3); hit = pg.evaluate("TEST.calls.some(c=>c[0]==='share')"); check(f'{n} {m} ilk 1 saniye kilitli' + (' (gec dokundu, sayilmaz)' if late else ''), late or not hit); pg.evaluate('TEST.calls.length=0'); time.sleep(1.2)
            shot(pg, f'{n}-5-sonuc-{m}'); d, a = box(pg, '#bDare'), box(pg, '#bAgain'); check(f'{n} {m} dugme ekranda ve 40px+', d['x'] >= 0 and d['y'] >= 0 and d['x'] + d['width'] <= w and d['height'] >= 40, d)
            gap = a['y'] - (d['y'] + d['height']); check(f'{n} {m} Tekrar dugmesinden uzak', gap >= 40, round(gap))
            pg.evaluate("()=>{window.FlixAds={showInterstitial:()=>{TEST.calls.push(['ad']);return Promise.resolve(true)}};INTER.runs=9;INTER.lastRun=0;INTER.last=0}")
            tap(pg, '#bDare'); pg.wait_for_function("TEST.calls.some(c=>c[0]==='share')"); time.sleep(.5)
            s = pg.evaluate("TEST.calls.find(c=>c[0]==='share')[1]"); print('   ', s['text']); check(f'{n} {m} paylasim', s['files'] == ['file:///cache/flix-arkana.png'] and '/indir/arkana/' in s['text'] and not pg.evaluate("TEST.calls.some(c=>c[0]==='ad')"))
            if n == 'l': (out / f'kart-{m}.png').write_bytes(base64.b64decode(pg.evaluate("TEST.files['flix-arkana.png']")))
            if m == 'endless':
                pg.evaluate("TEST.share='cancel'"); tap(pg, '#bDare'); time.sleep(1.5); check(n + ' vazgecince sessiz', not pg.locator('#toast.on').count())
                pg.evaluate("TEST.share='fail'"); tap(pg, '#bDare'); pg.wait_for_selector('#toast.on'); check(n + ' acilmazsa kisa mesaj', 'Paylaşım açılamadı' in pg.inner_text('#toast')); shot(pg, f'{n}-6-hata')
                time.sleep(2.5); tap(pg, '#bShop2'); pg.wait_for_selector('#shop.on'); check(n + ' magazaya giderken reklam yok', not pg.evaluate("TEST.calls.some(c=>c[0]==='ad')"))
            if m == 'story': tap(pg, '#bAgain'); time.sleep(.5); check(n + ' Tekrar reklam sirasinda bir reklam', pg.evaluate("TEST.calls.filter(c=>c[0]==='ad').length") == 1)
            check(f'{n} {m} hatasiz', not pg.errs, pg.errs[:3]); pg.context.close()
    # 3. shop
    for w, h, n in ((568, 320, 's'), (932, 430, 'l')):
        pg = page(w, h, 'app/www/index.html?debug'); tap(pg, '#menu .wallet .gems'); pg.wait_for_selector('#shop.on'); time.sleep(1); shot(pg, f'{n}-7-magaza')
        txt = pg.inner_text('#shopGrid'); print(txt[:1800]); check(n + ' magaza fiyati', '₺44,99' in txt and '$' not in txt); check(n + ' geri yukle', pg.locator('#bRestore').count() == 1)
        check(n + ' sabit yuzde etiketi yok', '%300' not in txt and 'Popüler' not in txt); check(n + ' en iyi deger dogru pakette', pg.evaluate("[...document.querySelectorAll('#shopGrid .it')].filter(e=>/En iyi/.test(e.textContent)).map(e=>e.dataset.a).join()") == 'iap:gems_15000,iap:coins_40000')
        pg.evaluate("$('shopGrid').scrollTop=430"); time.sleep(.5); shot(pg, f'{n}-8-magaza-elmas'); pg.evaluate("$('shopGrid').scrollTop=99999"); time.sleep(.3); shot(pg, f'{n}-9-magaza-son')
        tap(pg, '.it[data-a="iap:gems_500"] .buy'); time.sleep(.4); check(n + ' satin alma bir kez acilir', pg.evaluate('TEST.orders.join()') == 'gems_500' and 'Açılıyor' in pg.inner_text('.it[data-a="iap:gems_500"] .buy')); tap(pg, '.it[data-a="iap:gems_500"] .buy'); time.sleep(.3); check(n + ' cift dokunus ikinci siparis acmaz', pg.evaluate('TEST.orders.length') == 1)
        g = pg.evaluate("save.gems||0"); pg.evaluate("TEST.when.approved({products:[{id:'gems_500'}],transactionId:'t1',verify(){},finish(){}})"); time.sleep(.5); check(n + ' elmas geldi', pg.evaluate("save.gems") == g + 500 and '₺' in pg.inner_text('.it[data-a="iap:gems_500"] .buy'))
        tap(pg, '#shopTabs [data-t=skin]'); time.sleep(.6); pg.evaluate("save.coins=100;shopDraw()"); time.sleep(.6); tap(pg, '#shopGrid .it[data-a="hs:1"] .buy'); pg.wait_for_selector('#needL.on'); time.sleep(.5); shot(pg, f'{n}-10-yetersiz'); tap(pg, '#needOk'); time.sleep(.5); check(n + ' yetersizse pakete yol', '₺44,99' in pg.inner_text('#shopGrid')); check(n + ' magaza hatasiz', not pg.errs, pg.errs[:3]); pg.context.close()
        pg = page(w, h, 'app/www/index.html?debug&plat=android&store=none'); tap(pg, '#menu .wallet .gems'); pg.wait_for_selector('#shop.on'); time.sleep(1); txt = pg.inner_text('#shopGrid'); shot(pg, f'{n}-11-play-urunsuz')
        check(n + ' urunsuz magazada satis yok', 'satışta değil' in txt and '$' not in txt and '₺' not in txt and pg.locator('[data-a^="iap:"]').count() == 0 and 'App Store' not in txt)
        tap(pg, '#shopTabs [data-t=skin]'); pg.evaluate("save.coins=0;shopDraw()"); time.sleep(.6); tap(pg, '#shopGrid .it[data-a="hs:1"] .buy'); pg.wait_for_selector('#needL.on'); check(n + ' urunsuzde paket dugmesi yok', not pg.locator('#needOk').is_visible()); pg.context.close()
    # 4. web page (index.html): the card is downloaded, English phone
    pg = page(844, 390, 'index.html', mock=False, lang='en-US'); pg.evaluate("()=>{save.seenHow=1;newRun('endless')}"); time.sleep(3); pg.evaluate(FALL, ['endless', 6, 120, 95]); pg.wait_for_selector('#over.on'); time.sleep(1.6)
    try:
        with pg.expect_download(timeout=20000) as d: tap(pg, '#bDare')
        d.value.save_as(out / 'web-kart.png'); check('web: kart iniyor', d.value.suggested_filename == 'flix-arkana.png')
    except Exception as e: check('web: kart iniyor', False, str(e)[:200])
    check('web hatasiz', not pg.errs, pg.errs[:3]); shot(pg, 'web-sonuc')
print(f'\n{ok} ok, {bad} FAIL')
