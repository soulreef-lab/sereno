from playwright.sync_api import sync_playwright
from PIL import Image
import json
W='/home/claude/w/'; ok=ko=0
def v(n,c,x=''):
    global ok,ko
    if c: ok+=1
    else: ko+=1
    print('OK ' if c else 'KO ',n,x)
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(t,w=390,h=844,init=''):
        c=b.new_context(viewport={'width':w,'height':h},locale='it-IT',timezone_id='Europe/Rome',accept_downloads=True); g=c.new_page(); g.err=[]; g.on('pageerror',lambda e:g.err.append(str(e)[:200]))
        g.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('file','data','blob')) else r.abort())
        if init: g.add_init_script(init)
        g.clock.install(time=t); g.goto('file://'+W+'sereno4.html'); g.clock.run_for(300); g.locator('.ap-google').first.click(); g.get_by_text('Inizia dalla Pianura Fertile').click(); g.clock.run_for(500); return g
    st=lambda g:g.evaluate("JSON.parse(JSON.stringify(appState))"); T=lambda g:g.locator('#toast-text').inner_text()
    def pausa(g,m,fine=None):
        g.evaluate(f"setQuickTimer({m});startPauseSession()"); g.clock.run_for(1000)
        if fine is None: g.clock.fast_forward(m*60000); g.clock.run_for(2500)
        else: g.clock.fast_forward(fine*60000); g.evaluate('completeActiveSessionNow()'); g.clock.run_for(1500)
    def chiudi(g):
        while g.locator('#sorpresa-modal').is_visible(): g.evaluate('chiudiSorpresa()'); g.clock.run_for(200)
    rare=lambda g:sorted(st(g)['sorprese'])
    g=pg('2026-12-07T09:00:00')
    v('nessuna traccia delle rare all’inizio',g.evaluate("openHerbarium()") is None and not g.locator('#herbarium-rare').is_visible()); g.evaluate('closeHerbarium()')
    # costanza: 3 giorni di fila, pause chiuse prima (quindi niente bravura)
    pausa(g,30,16); r1=rare(g); g.clock.fast_forward(86400000); pausa(g,30,16); r2=rare(g); g.clock.fast_forward(86400000); pausa(g,30,16); r3=rare(g)
    v('3 giorni di fila: arriva solo la pianta',(r1,r2,r3)==([],[],['p7']) and g.locator('#sorpresa-modal').is_visible(),(r1,r2,r3)); g.wait_for_timeout(900); g.screenshot(path=W+'n1.png')
    with g.expect_download() as d: g.get_by_text('Condividi la scoperta').click()
    d.value.save_as(W+'n_cond1.png'); v('immagine da condividere',Image.open(W+'n_cond1.png').size==(1080,1080)); chiudi(g)
    g.evaluate('openHerbarium()'); v('dopo la prima compare il punto di domanda','Ofride' in g.locator('#herbarium-rare').inner_text() and 'si nasconde' in g.locator('#herbarium-rare').inner_text()); g.locator('#herbarium-rare button').click(); v('scheda della rara','Ophrys' in g.locator('#plant-detail-modal').inner_text(),g.locator('#detail-modal-time').inner_text()); g.evaluate('closePlantDetail();closeHerbarium()')
    # bravura: 3 pause intere di fila; sospendere azzera
    pausa(g,15); pausa(g,15); g.evaluate("setQuickTimer(15);startPauseSession()"); g.clock.run_for(60000); g.evaluate("togglePauseResumeActive()"); g.clock.run_for(5000); g.evaluate("togglePauseResumeActive()"); g.clock.run_for(900000); a=(st(g)['pauseDiFila'],rare(g)); pausa(g,5); pausa(g,15); pausa(g,15); bb=rare(g); pausa(g,15); c=rare(g)
    v('3 pause intere di fila: arriva l’animale',a==(0,['p7']) and bb==['p7'] and c==['p7','p8'],(a,bb,c)); chiudi(g)
    n=len(rare(g)); pausa(g,15); v('ogni rara arriva una volta sola',len(rare(g))==n and not g.locator('#sorpresa-modal').is_visible())
    # pausa intera con telefono chiuso vale lo stesso
    # giorno saltato
    g=pg('2026-12-07T09:00:00'); pausa(g,30,16); g.clock.fast_forward(86400000); pausa(g,30,16); g.clock.fast_forward(2*86400000); pausa(g,30,16); v('un giorno saltato interrompe la serie',rare(g)==[]); v('giorni di fila in Progressi',g.locator('#stat-giorni-fila').text_content()=='1')
    # rapidità: 4h in 2 giorni con pause interrotte
    g=pg('2026-12-07T09:00:00'); pausa(g,180,130); g.clock.fast_forward(86400000); pausa(g,180,112); v('bioma finito in fretta: animale e cartolina',rare(g)==['p8'] and g.locator('#postcard-modal').is_visible(),rare(g)); chiudi(g); g.wait_for_timeout(500); g.screenshot(path=W+'n2.png')
    with g.expect_download() as d: g.locator('#postcard-modal').get_by_text('Condividi').click()
    d.value.save_as(W+'n_cond2.png')
    g.locator('#postcard-next-btn').click(); s=st(g); v('bioma nuovo: contatori rari azzerati',s['currentBiomeIndex']==1 and s['giorniBioma']=={} and s['pauseDiFila']==0 and s['sorprese'])
    g=pg('2026-12-07T09:00:00'); g.evaluate("appState.currentBiomeIndex=1"); pausa(g,1440); v('timer acceso un giorno intero: non basta per la rapidità',rare(g)==[] and st(g)['biomeMinutesAccumulated']>=480,(rare(g),st(g)['giorniBioma'])); chiudi(g)
    g=pg('2026-12-07T09:00:00'); pausa(g,180,60); g.clock.fast_forward(3*86400000); pausa(g,180,90); pausa(g,180,95); v('bioma finito con calma: niente animale',rare(g)==[] and st(g)['biomeMinutesAccumulated']>=240)
    # mandala
    g=pg('2026-12-07T09:00:00'); g.locator('[data-tab=pratiche]').click(); g.clock.run_for(300); v('sei rituali',g.locator('#tab-pratiche .grid button').count()==6); g.get_by_text('Colora un mandala').click(); n=g.locator('#mandala-svg path').count(); L=g.locator('#mandala-svg path')
    tocca=lambda sel:g.evaluate("s=>document.querySelector(s).dispatchEvent(new MouseEvent('click',{bubbles:true}))",sel)
    tocca('[data-p="2-3"]'); g.clock.run_for(10000); tocca('[data-p="2-4"]'); g.clock.run_for(600000); tocca('[data-p="2-5"]'); g.locator('#mandala-giro-btn').click(); g.locator('#mandala-colori button').nth(7).click(); g.clock.run_for(5000); tocca('[data-p="4-0"]')
    c=st(g)['mandala']['colori']['0']; v('colora un pezzo e tutto il giro',len(c)==15 and c['2-3']=='#E08A4E' and c['4-11']=='#5B8DB8',(n,len(c))); g.wait_for_timeout(300); g.screenshot(path=W+'n3.png')
    g.locator('[data-tab=giardino]').click(); s=st(g); v('conta solo il tempo in cui si colora (10+20+5 s)',s['biomeMinutesAccumulated']*60+s['secondiResidui'] in(35,36,34),s['secondiResidui'])
    g.evaluate("apriMandala()"); 
    for k in range(40): tocca(f'[data-p="1-{k%24}"]'); g.clock.run_for(15000)
    g.locator('[data-tab=giardino]').click(); s=st(g); v('massimo 5 minuti al giorno sullo schermo',s['mandala']['secOggi']==300 and s['biomeMinutesAccumulated']==5,(s['mandala']['secOggi'],s['biomeMinutesAccumulated']))
    g.evaluate("apriMandala()"); g.locator('#tab-mandala').get_by_text('Togli').click(); v('togli l’ultimo',len(st(g)['mandala']['passi'])==29)
    with g.expect_download() as d: g.get_by_text('Coloralo su carta').click()
    d.value.save_as(W+'n_mand.png'); g.clock.run_for(300); v('su carta: scarica e prepara la pausa',Image.open(W+'n_mand.png').size==(1600,1600) and g.locator('#start-pause-main-btn').is_visible() and st(g)['activeTag']['label']=='Riposo',T(g))
    g.reload(); g.clock.run_for(300); v('mandala salvato',len(st(g)['mandala']['colori']['0'])>15); g.locator('.ap-google').first.click()
    for i in (1,2): g.evaluate(f"apriMandala();scegliMandala({i});appState.mandala.giroIntero=true;[0,1,2,3,4,5,6,7].forEach(k=>{{mandalaColore=MANDALA_COLORI[(k+{i})%8];const e=document.querySelector(`[data-p=\"${{k}}-0\"]`);e&&e.dispatchEvent(new MouseEvent('click',{{bubbles:true}}))}})"); g.wait_for_timeout(300); g.screenshot(path=W+f'n3_{i}.png')
    # cerchia
    g=pg('2026-12-07T09:00:00',init="window.__a=[];window.open=u=>{window.__a.push(u)};navigator.share=async x=>{window.__a.push(x)};"); g.locator('[data-tab=cerchia]').click(); g.get_by_text('Invita su WhatsApp').click(); g.get_by_text('Altro modo').click(); a=g.evaluate('__a'); v('inviti',a[0].startswith('https://wa.me/?text=Sto%20facendo') and 'Sereno' in a[1]['text'],a[1])
    # scudo
    g.locator('[data-tab=scudo]').click(); g.get_by_text('Modifica').click(); g.locator('[aria-label="Instagram: 5 minuti in meno"]').click(); g.locator('[aria-label="Scudo su TikTok"]').click(); g.locator('#rifugio-dalle').fill('21:30'); g.locator('#rifugio-btn').click(); g.get_by_text('Fatto').click(); s=st(g); v('limiti e orari modificati',s['monitoredApps'][0]['limit']==15 and s['monitoredApps'][1]['active'] is False and s['rifugio']=={'attivo':True,'dalle':'21:30','alle':'07:30'},s['rifugio'])
    P=g.locator('#monitored-apps-list button'); P.nth(1).click(); v('app libera: niente pausa',not g.locator('#mindful-shield-overlay').is_visible(),T(g))
    for k in range(3): P.nth(0).click(); x=g.locator('#shield-countdown').inner_text(); g.clock.run_for(11000); g.evaluate("resolveShield('proceed')")
    P.nth(0).click(); v('oltre il limite il respiro raddoppia',x=='5' and g.locator('#shield-countdown').inner_text()=='10',g.locator('#shield-dynamic-sub').inner_text()); g.clock.run_for(9000); v('bloccato fino a 10 secondi','pointer-events-none' in g.locator('#shield-actions').get_attribute('class')); g.clock.run_for(2000); g.evaluate("resolveShield('garden')")
    v('totale del giorno',g.locator('#scudo-totale').text_content()=='Oggi 15 di 45 min')
    v('rifugio a cavallo della mezzanotte',g.evaluate("[['21:29',0],['21:30',1],['03:00',1],['07:29',1],['07:30',0],['12:00',0]].every(([o,a])=>rifugioInCorso(new Date('2026-12-07T'+o+':00'))===!!a)")); g.clock.fast_forward(13*3600000); g.clock.run_for(31000); v('di notte il bosco è notturno','Notte' in g.locator('#circadian-pill-btn').text_content(),g.locator('#circadian-pill-btn').text_content())
    # profilo
    g.locator('[aria-label="Profilo e impostazioni"]').click(); g.locator('[aria-label="Più tempo"]').click(); v('limite dal profilo',st(g)['dailyLimitMinutes']==60 and g.locator('#profilo-limite').inner_text()=='1h'); g.get_by_text('Cambia').click(); v('domande con le scelte fatte',g.locator('#onboarding-limit-label').inner_text()=='60 min' and g.locator('#onboarding-inizia').inner_text()=='Salva le scelte'); g.get_by_text('Leggere libri').click(); g.locator('#onboarding-inizia').click(); g.locator('[data-tab=progressi]').click(); v('obiettivo in Progressi',g.locator('#progressi-obiettivo').inner_text()=='leggere di più',T(g)); g.locator('[data-umore=Calmo]').click(); v('umore del giorno',list(st(g)['umorePerGiorno'].values())==['Calmo'] and g.locator('[data-umore=Calmo]').get_attribute('aria-pressed')=='true')
    g.get_by_text('Pianta un albero vero').click(); v('pagina Plus, vendita spenta',g.locator('#plus-modal').is_visible() and g.locator('#plus-modal button[disabled]').count()==1); g.evaluate('chiudiPlus()')
    g.locator('#header-biome-badge').click(); g.get_by_text('E oltre la Terra?').click(); g.wait_for_timeout(300); v('esopianeti sfocati',g.locator('#esopianeti-griglia button').count()==6); g.locator('#esopianeti-griglia button').nth(2).click(); v('toccandoli si apre Plus sopra',g.evaluate("document.elementFromPoint(195,400).closest('#plus-modal')!==null")); g.evaluate('chiudiPlus();closeBiomesModal()')
    g.locator('[aria-label="Profilo e impostazioni"]').click()
    with g.expect_download() as d: g.get_by_text('Scarica i miei dati').click()
    v('dati scaricati',json.load(open(d.value.path()))['goal']=='Leggere di più'); g.locator('#cancella-btn').click(); g.get_by_text('Tieni tutto').click(); v('annulla cancellazione',st(g)['goal']=='Leggere di più'); g.locator('#cancella-btn').click(); g.locator('#cancella-conferma').get_by_text('Cancella',exact=True).click(); g.wait_for_timeout(500); g.clock.run_for(300); s=st(g); v('cancella tutto',s['goal']=='Ridurre i social' and s['onboardingCompleted'] is False and g.locator('#apertura').is_visible())
    v('nessun errore',g.err==[],g.err)
    # dati della versione precedente
    g=pg('2026-12-07T09:00:00'); g.evaluate("localStorage.setItem('sereno_v1_0_da_zero',JSON.stringify({onboardingCompleted:true,biomeMinutesAccumulated:100,currentBiomeIndex:1,completedPostcards:[{level:1,name:'Pianura Fertile',icon:'x',targetMinutes:240,date:'07 dic 2026',speciesSnapshot:[{id:'p1',icon:'a'}]}],minutiPerGiorno:{'2026-12-07':340},totalHistoricalMinutes:340}))"); g.reload(); g.clock.run_for(300); g.locator('.ap-google').first.click(); g.evaluate('openSavedPostcard(1)'); g.wait_for_timeout(500); v('i dati della versione di prima funzionano',g.locator('#postcard-caption-title').inner_text()=='Pianura Fertile • 6/6 specie' and g.err==[],g.err)
    # tutti i biomi
    g=pg('2026-12-07T12:00:00'); F=[]
    for i in range(7):
        g.evaluate(f"appState.currentBiomeIndex={i};appState.biomeMinutesAccumulated=BIOMES_PROGRESSION[{i}].targetMinutes;BIOMES_PROGRESSION[{i}].rare.forEach(s=>appState.sorprese[s.id]={{quando:'oggi'}});applyCircadianAndWeather();renderGardenAndFauna();updateAllUI();startPauseSession()"); g.clock.run_for(3500); g.wait_for_timeout(700); g.screenshot(path=W+f'bi{i}.png',clip={'x':0,'y':45,'width':390,'height':430}); F.append(Image.open(W+f'bi{i}.png').convert('RGB').copy()); g.evaluate('cancelActiveSession()')
    S=Image.new('RGB',(398*4,438*2),'#777'); [S.paste(f,((i%4)*398,(i//4)*438)) for i,f in enumerate(F)]; S.save(W+'BIOMI.png'); v('sette biomi senza errori',g.err==[],g.err)
    b.close()
print('riusciti',ok,'falliti',ko)
I=[Image.open(W+f).convert('RGB') for f in['n1.png','n2.png','n3.png','n3_1.png','n3_2.png']]+[Image.open(W+'n_cond1.png').convert('RGB').resize((600,600)),Image.open(W+'n_cond2.png').convert('RGB')]
S=Image.new('RGB',(sum(i.width+8 for i in I[:5]),844+620),'#777'); x=0
for i in I[:5]: S.paste(i,(x,0)); x+=i.width+8
S.paste(I[5],(0,852)); S.paste(I[6],(620,852)); S.save(W+'NUOVE.png')
