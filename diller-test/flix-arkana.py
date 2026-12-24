FALL = "([w,k,t])=>{G.wave=w;G.kills=k;G.time=t;G.bestCombo=57;G.score=k*37;G.revived=true;G.hp=0;G.state='dying';G.dieT=0;G.fell=true;CARD.want=true;INTER.minRunSec=1e9}"
def ilk(b, l, d):
    g = P(b, l, d); g.p.wait_for_selector('#flixIntro', state='detached'); time.sleep(1); print('dil', l, g.ev("()=>[document.documentElement.lang,FlixI18n.lang,localStorage.flixLegalLang]")); g.scan('01-acilis'); g.tap('#bPlay'); g.scan('02-modlar'); g.tap('.mode[data-m=story]'); g.scan('03-nasil'); g.tap('#bHowOk', 5); g.scan('04-cizgi-roman'); g.tap('#bComicSkip', 2); g.scan('05-oyun'); g.end()
def ekranlar(b, l, d):
    g = P(b, l, d, 'arkana4', {'seenHow': 1, 'coins': 900, 'gems': 50}); g.p.wait_for_selector('#flixIntro', state='detached'); time.sleep(1); g.tap('#bSet'); g.scan('10-ayar'); g.ev("()=>screen('menu')"); g.tap('#menu .wallet .gems')
    n = g.ev("()=>document.querySelectorAll('#shopTabs [data-t]').length")
    for i in range(n): g.ev("i=>document.querySelectorAll('#shopTabs [data-t]')[i].click()", i); time.sleep(.6); g.scan('11-magaza%d' % i); g.ev("()=>{$('shopGrid').scrollTop=430}"); g.scan('11-magaza%d-alt' % i)
    g.ev("()=>{shopTab&&0;save.coins=0;}") if False else None; g.end()
def sonuc(b, l, d):
    for m, w, k, t in (('endless', 23, 1412, 688), ('story', 17, 846, 402), ('boss', 3, 60, 190), ('hunt', 1, 512, 240)):
        g = P(b, l, d, 'arkana4', {'seenHow': 1, 'coins': 900}); g.p.wait_for_selector('#flixIntro', state='detached'); g.ev("m=>{newRun(m);if(CM.on)comicClose();G.maxHp=G.hp=9999}", m); g.ev("w=>{G.wave=w;const T=['walker','archer','brute','zombie','bot','runner'];for(let i=0;i<30;i++){const a=i*2.4,d=4+i*.16;try{addEnemy(T[i%6],Math.cos(a)*d,Math.sin(a)*d)}catch(e){}}}", w); time.sleep(2.5); g.scan('20-oyun-' + m)
        if m == 'hunt': g.ev('()=>{G.flixGot=31}')
        g.ev(FALL, [w, k, t]); g.p.wait_for_selector('#over.on'); time.sleep(1.5); g.scan('21-sonuc-' + m); g.tap('#bDare'); g.card(m); g.end()
STEPS = [ilk, ekranlar, sonuc]
