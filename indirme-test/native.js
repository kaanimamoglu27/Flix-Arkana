// Test only: in the simulator / emulator a short run is played, then the real share sheet opens
(() => { const ev = (f, t) => setTimeout(() => { try { f(); } catch (e) { console.error('TEST', e && e.message); } }, t);
  ev(() => { newRun('endless'); }, 14000); ev(() => { startWave(12); G.hp = G.maxHp = 9999; }, 16000);
  ev(() => { G.revived = true; G.state = 'dying'; G.dieT = 0; CARD.want = true; }, 26000);
  ev(() => { console.log('TEST share button'); $('bDare').click(); }, 33000);
  const s = FlixShare.send; FlixShare.send = (...a) => s(...a).then(r => { console.log('TEST share result ' + r); return r; }); })();
