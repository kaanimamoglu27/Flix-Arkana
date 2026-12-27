exec((HERE / "tur_gun.py").read_text(encoding="utf-8"))
KEY='arkana4'; OLD={'seenHow':1,'coins':900,'gems':50,'bestWave':12,'bestKills':300,'day':'2099-01-01'}; IDS=['kill','wave','run']; FIRST=400; BACK=500; DAYS=[]; VAL="()=>save.coins"
def READY(g): g.p.wait_for_selector('#flixIntro',state='detached'); time.sleep(2)
def FIRSTDO(g): g.ev("()=>{newRun('endless');if(CM.on)comicClose();for(let i=0;i<14;i++)addEnemy('walker',Math.cos(i)*5,Math.sin(i)*5)}"); time.sleep(1); g.ev("()=>{G.maxHp=G.hp=9999;for(const e of [...G.enemies])if(!e.dead)pop(e,9999)}")
def MENU(g): g.ev("()=>toMenu()")
def KART(g):
    g.ev("()=>{newRun('endless');if(CM.on)comicClose()}"); time.sleep(2); g.ev("([w,k,t])=>{G.wave=w;G.kills=k;G.time=t;G.bestCombo=57;G.score=k*37;G.revived=true;G.hp=0;G.state='dying';G.dieT=0;G.fell=true;CARD.want=true;INTER.minRunSec=1e9}",[23,1412,688]); g.p.wait_for_selector('#over.on'); time.sleep(1.5); g.tap('#bDare')
