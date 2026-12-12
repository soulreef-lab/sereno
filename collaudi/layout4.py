# cerca testi tagliati e contenuti fuori dai riquadri
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
W='/home/claude/w/'
JS='''()=>{const out=[];const shell=document.querySelector('#app-shell').getBoundingClientRect();
const top=[...document.querySelectorAll('#app-shell > div')].filter(e=>getComputedStyle(e).display!='none'&&e.id!='toast-banner'&&e.offsetHeight).sort((a,b)=>(+getComputedStyle(a).zIndex||0)-(+getComputedStyle(b).zIndex||0));
const root=top.length?top[top.length-1]:document.querySelector('#app-shell');
root.querySelectorAll('button,p,h1,h2,h3,span,label').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||getComputedStyle(e).visibility=='hidden'||e.classList.contains('sr-only'))return;
 const t=(e.innerText||'').trim().slice(0,34).replace(/\\n/g,' ');if(!t)return;
 let p=e.parentElement;while(p&&p!=document.body){const c=getComputedStyle(p);if(c.overflowY=='auto')break;if(c.overflowY!='visible'){const q=p.getBoundingClientRect();if(r.bottom>q.bottom+2||r.top<q.top-2||r.right>q.right+2){out.push('FUORI '+t);break}}p=p.parentElement}
 if(e.tagName=='BUTTON'||!e.children.length){if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!='visible'&&!e.closest('#selected-plant-info'))out.push('TRONCATO '+t)}});
 const ch=[...document.querySelectorAll('.tab-view:not(.hidden) > *')].filter(x=>x.offsetHeight).map(x=>x.getBoundingClientRect());for(let i=1;i<ch.length;i++)if(ch[i].top<ch[i-1].bottom-1)out.push('SOVRAPPOSTI '+i);
 const m=document.querySelector('main').getBoundingClientRect();ch.forEach((q,i)=>{if(q.bottom>m.bottom+2)out.push('OLTRE '+i)});return [...new Set(out)]}'''
VISTE={'domande':"document.getElementById('onboarding-overlay').classList.remove('hidden')",'bosco':"switchTab('giardino')",'pausa':"appState.biomeMinutesAccumulated=230;appState.sorprese={p7:{quando:'7 dicembre 2026'},p8:{quando:'7 dicembre 2026'}};renderGardenAndFauna();updateInspectorBarForLatestUnlocked();startPauseSession()",'rituali':"cancelActiveSession();switchTab('pratiche')",'mandala':"apriMandala()",'leggi':"switchTab('lettura')",'ascolta':"switchReadingMode('audio',document.querySelectorAll('.read-mode-tab')[1])",'scudo':"switchTab('scudo')",'scudo2':"modificaScudo()",'scudo3':"modificaScudo();appState.monitoredApps[0].used=20;triggerMindfulShield('ig')",'progressi':"document.getElementById('mindful-shield-overlay').classList.add('hidden');appState.minutiPerGiorno[chiaveGiorno()]=95;appState.totalHistoricalMinutes=1230;renderWeeklyChart();updateAllUI();switchTab('progressi')",'cerchia':"switchTab('cerchia')",'biomi':"openBiomesModal()",'eso':"mostraMondi('esopianeti')",'plus':"apriPlus()",'profilo':"chiudiPlus();closeBiomesModal();apriProfilo()",'erbario':"chiudiProfilo();openHerbarium()",'specie':"openSpeciesDetailFromHerbarium(0,'p4')",'sorpresa':"closePlantDetail();closeHerbarium();sorpreseInCoda.push({sp:BIOMES_PROGRESSION[0].rare[1],biome:BIOMES_PROGRESSION[0]});mostraProssimaSorpresa()",'cartolina':"chiudiSorpresa();openPostcardForCurrentBiome(true)"}
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [tuple(map(int,a.split('x'))) for a in sys.argv[1:]]:
        c=b.new_context(viewport={'width':w,'height':h},locale='it-IT',timezone_id='Europe/Rome'); g=c.new_page(); g.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('file','data')) else r.abort()); g.goto('file://'+W+'sereno4.html')
        g.add_style_tag(content='*{animation:none!important;transition:none!important}#toast-banner{display:none}'); g.evaluate("document.getElementById('apertura').classList.add('hidden')"); F=[]
        for n,js in VISTE.items():
            if n=='bosco': g.evaluate("completeOnboarding(true)")
            g.evaluate(js); g.wait_for_timeout(250); o=g.evaluate(JS); g.screenshot(path=W+f'L_{n}.png'); F.append(Image.open(W+f'L_{n}.png').convert('RGB').copy())
            if o: print(w,h,n,o)
        S=Image.new('RGB',((w+8)*7,(h+8)*3),'#777')
        for i,m in enumerate(F): S.paste(m,((i%7)*(w+8),(i//7)*(h+8)))
        S.save(W+f'LAY_{w}x{h}.png'); c.close()
    b.close()
