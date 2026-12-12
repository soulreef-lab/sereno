from playwright.sync_api import sync_playwright
W='/home/claude/w/'; ok=ko=0
def v(n,c,x=''):
    global ok,ko
    if c: ok+=1
    else: ko+=1
    print('OK ' if c else 'KO ',n,x)
GEO="window.__g=0;window.__esito=%s;Object.defineProperty(navigator,'geolocation',{value:{getCurrentPosition(a,b){window.__g++;setTimeout(()=>window.__esito=='ok'?a({coords:{latitude:44.49381,longitude:11.33875}}):b({code:window.__esito=='no'?1:3}),50)}}});navigator.permissions.query=async()=>({state:window.__perm||'granted'});"
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(t,geo="'ok'",code=61,net=True):
        c=b.new_context(viewport={'width':390,'height':844},locale='it-IT',timezone_id='Europe/Rome'); g=c.new_page(); g.err=[]; g.url_m=[]; g.on('pageerror',lambda e:g.err.append(str(e)[:160])); g.on('dialog',lambda d:d.dismiss())
        def rt(r):
            u=r.request.url
            if 'open-meteo' in u: g.url_m.append(u); return r.fulfill(json={'current_weather':{'weathercode':code}},headers={'Access-Control-Allow-Origin':'*'}) if net else r.abort()
            return r.continue_() if u.startswith(('file','data')) else r.abort()
        g.route('**/*',rt); g.add_init_script(GEO%geo); g.clock.install(time=t); g.goto('file://'+W+'sereno4.html'); g.clock.run_for(300); return g
    def entra(g,prima=True):
        g.locator('.ap-google').first.click()
        if prima: g.get_by_text('Inizia dalla Pianura Fertile').click()
        g.clock.run_for(400)
    st=lambda g:g.evaluate("JSON.parse(JSON.stringify(appState))"); T=lambda g:g.locator('#toast-text').inner_text(); tm=lambda g:g.locator('#active-timer-display').inner_text()
    g=pg('2026-12-09T10:00:00'); entra(g)
    v('1 nessun pulsante che regala minuti',g.evaluate("!document.body.innerHTML.includes('simulateAdd')&&typeof window.simulateAddPauseMinutes=='undefined'") and g.get_by_text('+15m').count()==0 and g.get_by_text('+1h').count()==0)
    v('4 posizione non chiesta all’avvio',g.evaluate('__g')==0 and g.url_m==[], g.locator('#weather-pill-btn').inner_text())
    g.locator('[data-tag=Studio]').click(); g.locator('[data-minuti="30"]').click(); g.locator('#start-pause-main-btn').click(); g.clock.run_for(60000)
    g.reload(); g.clock.run_for(200); g.clock.fast_forward(600000); entra(g,False); t=tm(g); v('2 chiusa e riaperta: continua',t[:3] in('18:','19:') and g.locator('#selector-active-view').is_visible(),(t,T(g),g.locator('#active-session-tag-pill').inner_text()))
    g.locator('#active-pause-resume-btn').click(); a=tm(g); g.reload(); g.clock.run_for(200); g.clock.fast_forward(3600000); entra(g,False); v('2 sospesa: resta ferma',abs(int(tm(g)[:2])*60+int(tm(g)[3:])-int(a[:2])*60-int(a[3:]))<=1 and g.locator('#active-pause-resume-btn').inner_text()=='▶',(a,tm(g),T(g)))
    g.locator('#active-pause-resume-btn').click(); g.clock.run_for(5000); g.reload(); g.clock.run_for(200); g.clock.fast_forward(7200000); entra(g,False); s=st(g); v('2 finita da chiusa: 30 minuti, una volta sola',s['biomeMinutesAccumulated']==30 and s['pausaSalvata'] is None,(s['biomeMinutesAccumulated'],s['sblocchiSpecie']))
    g.reload(); g.clock.run_for(200); entra(g,False); v('2 nessun doppio accredito',st(g)['biomeMinutesAccumulated']==30 and g.locator('#start-pause-main-btn').is_visible()); v('2 attività ricordata',g.locator('#prep-selected-tag-badge').inner_text().endswith('Studio'))
    g.locator('#start-pause-main-btn').click(); g.clock.run_for(3000); g.evaluate('cancelActiveSession()'); g.reload(); g.clock.run_for(200); entra(g,False); v('2 annullata: non torna',g.locator('#start-pause-main-btn').is_visible() and st(g)['biomeMinutesAccumulated']==30)
    g.evaluate("switchTab('scudo',null)"); lab=g.locator('label:has(#shield-master-toggle)'); lab.click(); g.locator('#monitored-apps-list button').first.click(); g.clock.run_for(300); v('3 spento: niente pausa',not g.locator('#mindful-shield-overlay').is_visible(),T(g)); g.wait_for_timeout(400); g.screenshot(path=W+'q1.png')
    g.reload(); g.clock.run_for(200); entra(g,False); g.evaluate("switchTab('scudo',null)"); v('3 resta spento dopo la riapertura',not g.locator('#shield-master-toggle').is_checked(),g.locator('#shield-status-text').inner_text()); lab.click(); g.locator('#monitored-apps-list button').first.click(); v('3 riacceso: la pausa torna',g.locator('#mindful-shield-overlay').is_visible()); g.clock.run_for(6000); g.evaluate("resolveShield('garden')")
    g.locator('#weather-pill-btn').click(); v('4 spiegazione prima del permesso',g.evaluate('__g')==0 and 'arrotondata' in g.locator('#meteo-modal').inner_text()); g.locator('#meteo-posizione-btn').click(); g.clock.run_for(200); g.wait_for_timeout(300); v('4 meteo vero (pioggia)',g.locator('#weather-pill-btn').inner_text().endswith('Pioggia') and not g.locator('#meteo-modal').is_visible(),g.url_m); v('4 coordinate arrotondate e non salvate','latitude=44.5&longitude=11.3' in g.url_m[0] and '44.4' not in g.evaluate("JSON.stringify(localStorage)"))
    g.reload(); g.clock.run_for(300); g.wait_for_timeout(300); v('4 se già concessa, si aggiorna da solo',len(g.url_m)==2); entra(g,False); g.locator('#weather-pill-btn').click(); g.locator('[data-meteo=snow]').click(); g.reload(); g.clock.run_for(300); entra(g,False); v('4 scelta a mano ricordata',g.locator('#weather-pill-btn').inner_text().endswith('Neve') and len(g.url_m)==2); v('nessun errore',g.err==[],g.err)
    for e,n,net in [("'no'",'negata',True),("'x'",'non trovata',True),("'ok'",'servizio fermo',False)]:
        h=pg('2026-12-09T10:00:00',e,61,net); entra(h); h.locator('#weather-pill-btn').click(); h.locator('#meteo-posizione-btn').click(); h.clock.run_for(200); h.wait_for_timeout(300); v('4 '+n,h.locator('#meteo-esito').inner_text()!='' and h.locator('#meteo-posizione-btn').is_enabled(),h.locator('#meteo-esito').inner_text()); h.screenshot(path=W+'q2.png')
    import re; s=open(W+'src.html',encoding='utf8').read(); v('5 nessun testo sotto 11 px',min(int(x) for x in re.findall(r'text-\[(\d+)px\]',s))>=11)
    b.close()
print('riusciti',ok,'falliti',ko)
