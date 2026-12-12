from playwright.sync_api import sync_playwright
from PIL import Image
W='/home/claude/w/'; ok=0; ko=0
def v(n,c,x=''):
    global ok,ko
    if c: ok+=1
    else: ko+=1
    print('OK ' if c else 'KO ',n,x)
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(t,w=390,h=844,voce=True):
        c=b.new_context(viewport={'width':w,'height':h},locale='it-IT',timezone_id='Europe/Rome'); g=c.new_page(); g.err=[]; g.on('pageerror',lambda e:g.err.append(str(e)[:160]))
        g.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('file','data')) else r.abort())
        if voce: g.add_init_script("window.SpeechSynthesisUtterance=function(t){this.text=t};Object.defineProperty(window,'speechSynthesis',{value:{speak(u){this.u=u;setTimeout(()=>{u.onstart&&u.onstart();this.t=setTimeout(()=>u.onend&&u.onend(),18000)},500)},cancel(){clearTimeout(this.t)}}})")
        g.clock.install(time=t); g.goto('file://'+W+'sereno4.html'); g.clock.run_for(300); return g
    def entra(g): g.locator('.ap-google').first.click(); g.get_by_text('Inizia dalla Pianura Fertile').click(); g.clock.run_for(3500)
    st=lambda g:g.evaluate("JSON.parse(JSON.stringify(appState))")
    toast=lambda g:g.locator('#toast-text').inner_text()
    g=pg('2026-12-09T10:00:00'); entra(g); s=st(g)
    v('zero',s['biomeMinutesAccumulated']==0 and s['friends']==[] and s['bookPagesRead']==0 and all(a['used']==0 for a in s['monitoredApps']))
    v('intestazioni',g.locator('#biome-hours-progress-text').inner_text()=='0m / 4h', g.locator('#prep-biome-hint').inner_text()); g.wait_for_timeout(700); g.screenshot(path=W+'t1.png')
    g.locator('#start-pause-main-btn').click(); g.clock.run_for(3000); g.get_by_text('Finisci').click(); s=st(g)
    v('finisci dopo 3 s: zero minuti',s['biomeMinutesAccumulated']==0 and s['secondiResidui'] in (3,4),toast(g))
    g.locator('#start-pause-main-btn').click(); g.clock.run_for(600000); g.locator('#active-pause-resume-btn').click(); g.clock.run_for(300000); t=g.locator('#active-timer-display').inner_text(); g.locator('#active-pause-resume-btn').click(); g.clock.run_for(301000); s=st(g)
    v('sospensione non conta',t=='05:00' and s['biomeMinutesAccumulated']==15,(t,s['biomeMinutesAccumulated'],toast(g)))
    v('specie sbloccata con dati veri',list(s['sblocchiSpecie'].values()),s['sblocchiSpecie'])
    g.locator('#start-pause-main-btn').click(); g.clock.run_for(1000); g.clock.fast_forward(3600000); g.clock.run_for(1500); s=st(g)
    v('telefono bloccato 1 h su pausa 15m: 15 minuti',s['biomeMinutesAccumulated']==30,s['minutiPerGiorno'])
    v('mercoledi nel grafico',g.evaluate("settimanaInCorso().map(x=>x.nome+x.minuti+(x.oggi?'*':''))")[2]=='Mer30*',g.evaluate("settimanaInCorso().map(x=>x.nome+x.minuti+(x.oggi?'*':''))"))
    # pratiche
    g.evaluate("switchTab('pratiche',null)"); g.clock.run_for(400); g.screenshot(path=W+'t2.png'); g.evaluate("startGuidedPractice('anchor')"); g.clock.run_for(52000); v('ritmo respiro','…' in g.locator('#guided-voice-prompt').inner_text(),g.locator('#guided-voice-prompt').inner_text()); g.wait_for_timeout(300); g.screenshot(path=W+'t3.png'); g.clock.run_for(18000); g.get_by_text('Termina qui').click(); s=st(g)
    v('pratica interrotta a 70 s',s['biomeMinutesAccumulated']==31 and s['secondiResidui'] in (13,14,15),(toast(g),s['secondiResidui']))
    for k,m in [('anchor',3),('forest_grounding',5),('body_scan',4),('evening_release',5),('quick_reset',1)]:
        a=st(g)['biomeMinutesAccumulated']; g.evaluate(f"startGuidedPractice('{k}')"); g.clock.run_for(m*60000-2000); ap=g.locator('#guided-player-overlay').is_visible(); g.clock.run_for(2600); v('pratica '+k,ap and st(g)['biomeMinutesAccumulated']-a==m and not g.locator('#guided-player-overlay').is_visible())
    # lettura
    g.evaluate("switchTab('lettura',null)"); a=st(g); g.locator('#reading-excerpt-btn').click(); g.clock.run_for(42000); txt=g.locator('#reading-excerpt-btn').inner_text(); g.wait_for_timeout(300); g.screenshot(path=W+'t4.png'); g.locator('#reading-excerpt-btn').click(); s=st(g)
    v('lettura 42 s',s['biomeMinutesAccumulated']*60+s['secondiResidui']-a['biomeMinutesAccumulated']*60-a['secondiResidui']==42,(txt,toast(g)))
    a=st(g); g.locator('#reading-excerpt-btn').click(); g.clock.run_for(3600000); g.locator('#reading-excerpt-btn').click(); v('lettura dimenticata aperta: max 5 min',st(g)['biomeMinutesAccumulated']-a['biomeMinutesAccumulated']==5)
    a=st(g); g.get_by_text('+10 pagine').click(); s=st(g); v('pagine senza minuti',s['bookPagesRead']==10 and s['biomeMinutesAccumulated']==a['biomeMinutesAccumulated'])
    g.get_by_text('Leggo ora').click(); g.clock.run_for(300); v('leggo ora porta al bosco',g.locator('#start-pause-main-btn').is_visible() and st(g)['activeTag']['label']=='Lettura',toast(g))
    # ascolto
    g.evaluate("switchTab('lettura',null)"); g.get_by_text('Ascolta',exact=False).first.click(); a=st(g); g.locator('#audiobook-play-btn').click(); g.clock.run_for(25000); s=st(g); v('ascolto conta la voce (18 s)',s['biomeMinutesAccumulated']*60+s['secondiResidui']-a['biomeMinutesAccumulated']*60-a['secondiResidui']==18,toast(g)); g.wait_for_timeout(200); g.screenshot(path=W+'t5.png')
    # doppio conteggio
    g.evaluate("switchTab('giardino',null)"); g.locator('#start-pause-main-btn').click(); g.clock.run_for(60000); a=st(g); g.evaluate("switchTab('lettura',null);switchReadingMode('read',document.querySelector('.read-mode-tab'))"); g.locator('#reading-excerpt-btn').click(); g.clock.run_for(30000); g.locator('#reading-excerpt-btn').click(); v('niente doppio conteggio',st(g)['biomeMinutesAccumulated']==a['biomeMinutesAccumulated'] and st(g)['secondiResidui']==a['secondiResidui'],toast(g)); g.evaluate("cancelActiveSession()"); v('annulla non conta',st(g)['biomeMinutesAccumulated']==a['biomeMinutesAccumulated'])
    # scudo
    g.evaluate("switchTab('scudo',null)"); a=st(g)
    for c in ['garden','book','proceed']: g.evaluate("triggerMindfulShield('ig')"); g.clock.run_for(6000); g.evaluate(f"resolveShield('{c}')"); print('   ',c,toast(g))
    s=st(g); v('scudo senza minuti',s['biomeMinutesAccumulated']==a['biomeMinutesAccumulated'] and s['interceptionsToday']==3)
    g.evaluate("switchTab('cerchia',null)"); g.clock.run_for(4000); g.wait_for_timeout(300); g.screenshot(path=W+'t6.png')
    m=st(g)['biomeMinutesAccumulated']; g.reload(); g.clock.run_for(500); v('i dati restano dopo la riapertura',st(g)['biomeMinutesAccumulated']==m); g.clock.fast_forward(86400000); g.clock.run_for(31000); s=st(g); v('giorno dopo: scudo azzerato',s['interceptionsToday']==0 and s['monitoredApps'][0]['used']==0,g.evaluate("settimanaInCorso().map(x=>x.nome+x.minuti+(x.oggi?'*':''))")); v('nessun errore',g.err==[],g.err)
    # mezzanotte domenica-lunedi
    g=pg('2026-12-13T23:50:00'); entra(g); g.evaluate("setQuickTimer(30)"); g.evaluate("startPauseSession()"); g.clock.run_for(1801000); s=st(g); v('pausa a cavallo della mezzanotte',s['minutiPerGiorno'].get('2026-12-13') in(9,10) and sum(s['minutiPerGiorno'].values())==30,(s['minutiPerGiorno'],g.locator('#stat-week-saved').inner_text()))
    # 24h e completamento bioma
    g=pg('2026-12-09T08:00:00'); entra(g); g.evaluate("setQuickTimer(1440)"); g.evaluate("startPauseSession()"); g.clock.fast_forward(90000000); g.clock.run_for(2500); s=st(g); v('24 ore su due giorni',s['minutiPerGiorno'],s['minutiPerGiorno']); v('bioma completato',g.locator('#postcard-modal').is_visible() and len(s['completedPostcards'])==1,g.err)
    # vecchi dati finti ignorati, voce assente
    g=pg('2026-12-09T08:00:00',360,640); g.evaluate("localStorage.setItem('sereno_v1_0_final',JSON.stringify({biomeMinutesAccumulated:90,onboardingCompleted:true}))"); g.reload(); g.clock.run_for(300); v('vecchia demo ignorata',st(g)['biomeMinutesAccumulated']==0); entra(g)
    for t in ['giardino','pratiche','lettura','cerchia']: g.evaluate(f"switchTab('{t}',null)"); g.clock.run_for(400); g.wait_for_timeout(200); g.screenshot(path=W+f'm_{t}.png')
    b.close()
print('riusciti',ok,'falliti',ko)
def sheet(n,fs):
    I=[Image.open(W+f+'.png').convert('RGB') for f in fs]; S=Image.new('RGB',(sum(i.width+12 for i in I),max(i.height for i in I)),'#888'); x=0
    for i in I: S.paste(i,(x,0)); x+=i.width+12
    S.save(W+n)
sheet('C.png',['t1','t3','t4','t5','t6']); sheet('D.png',['m_giardino','m_pratiche','m_lettura','m_cerchia'])
