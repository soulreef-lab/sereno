def scheda(onclick,icona,durata,titolo,testo,c):
    return f'''
          <button type="button" onclick="{onclick}" class="bg-white p-3 rounded-2xl shadow-card border border-cremaScuro/60 flex flex-col text-left active:scale-[0.98] transition min-h-0 overflow-hidden">
            <span class="w-full flex items-start justify-between"><span class="rituale-icona leading-none">{icona}</span><span class="text-[12px] font-bold text-{c} bg-{c}/10 px-2 py-0.5 rounded-full whitespace-nowrap">{durata}</span></span>
            <span class="font-serif font-bold text-[15px] text-muschio mt-auto pt-2 leading-tight">{titolo}</span>
            <span class="rituale-testo text-[13px] text-testoTenue mt-1 leading-snug">{testo}</span>
          </button>'''
MINI='<svg viewBox=\'-12 -12 24 24\' width=\'1em\' height=\'1em\' aria-hidden=\'true\'>'+''.join(f"<ellipse cx='0' cy='-7' rx='2.6' ry='4.6' fill='{'#C97B52' if k%2 else '#4A6B53'}' transform='rotate({k*45})'/>" for k in range(8))+"<circle r='2.6' fill='#E2A482'/></svg>"
RITUALI='''      <section id="tab-pratiche" class="tab-view hidden flex-1 flex flex-col gap-2.5 min-h-0">
        <div class="shrink-0">
          <h2 class="font-serif text-xl font-bold text-muschio">Rituali</h2>
          <p class="text-sm text-testoTenue leading-snug">Scegline uno al posto dello scroll.</p>
        </div>
        <div class="flex-1 grid grid-cols-2 grid-rows-3 gap-2.5 min-h-0">'''+''.join([
 scheda("startGuidedPractice('anchor')",'🌬️','3 min','Ancoraggio al respiro','Rallenta prima di aprire i social.','salvia'),
 scheda("startGuidedPractice('forest_grounding')",'🌲','5 min','Radicamento nel bosco','Una passeggiata a occhi chiusi.','salvia'),
 scheda("startGuidedPractice('body_scan')",'✨','4 min','Riposo di occhi e corpo','Sciogli collo, spalle e sguardo.','salvia'),
 scheda("startGuidedPractice('evening_release')",'🌙','5 min','Distensione 4-7-8','Un respiro lento prima di dormire.','salvia'),
 scheda("switchTab('lettura')",'📖','Quanto vuoi','Lettura','Estratti, voce o il tuo libro di carta.','terracotta'),
 scheda("apriMandala()",MINI,'Schermo o carta','Colora un mandala','Un colore alla volta, senza fretta.','terracotta')])+'''
        </div>
        <div class="bg-muschio text-crema rounded-2xl p-3 shadow-soft flex items-center justify-between gap-3 shrink-0">
          <div class="min-w-0">
            <div class="font-serif text-base font-bold leading-tight">Reset silenzioso</div>
            <div class="text-sm text-crema/80">60 secondi, quando è troppo</div>
          </div>
          <button type="button" onclick="startGuidedPractice('quick_reset')" class="px-4 py-2.5 rounded-xl bg-terracotta hover:bg-terracottaChiaro text-white font-semibold text-sm shadow-sm transition shrink-0">Inizia ora</button>
        </div>
      </section>

      <!-- ================================================================= -->
      <!-- MANDALA (SI APRE DAI RITUALI)                                     -->
      <!-- ================================================================= -->
      <section id="tab-mandala" class="tab-view hidden flex-1 flex flex-col gap-2 min-h-0">
        <div class="flex items-center justify-between gap-2 shrink-0">
          <button type="button" onclick="switchTab('pratiche')" class="text-sm font-semibold text-muschio bg-cremaScuro px-3.5 py-2 rounded-full shrink-0">← Rituali</button>
          <div id="mandala-scelta" class="bg-cremaScuro/80 p-0.5 rounded-xl flex gap-0.5"></div>
        </div>
        <div class="flex-1 min-h-0 bg-white rounded-3xl shadow-card p-1.5 flex items-center justify-center">
          <svg id="mandala-svg" viewBox="-101 -101 202 202" class="w-full h-full block" role="img" aria-label="Mandala da colorare" onclick="coloraMandala(event)"></svg>
        </div>
        <div id="mandala-colori" class="grid grid-cols-9 gap-1.5 shrink-0" role="group" aria-label="Colori"></div>
        <div class="grid grid-cols-2 gap-2 shrink-0">
          <button type="button" id="mandala-giro-btn" onclick="cambiaGiroMandala()" class="py-2.5 rounded-xl bg-cremaScuro text-muschio font-semibold text-sm"></button>
          <button type="button" onclick="annullaMandala()" class="py-2.5 rounded-xl bg-cremaScuro text-muschio font-semibold text-sm">↩ Togli l’ultimo</button>
        </div>
        <button type="button" onclick="mandalaSuCarta()" class="w-full py-3 rounded-2xl bg-salvia hover:bg-muschio text-crema font-semibold text-[15px] transition shrink-0">Coloralo su carta</button>
        <p class="text-[12px] text-testoTenue text-center leading-snug shrink-0">Su carta conta tutta la pausa. Sullo schermo, al massimo 5 minuti al giorno.</p>
      </section>
'''
PROGRESSI='''      <!-- ================================================================= -->
      <!-- PROGRESSI                                                         -->
      <!-- ================================================================= -->
      <section id="tab-progressi" class="tab-view hidden flex-1 flex flex-col justify-between gap-2.5 min-h-0">
        <div class="shrink-0">
          <h2 class="font-serif text-xl font-bold text-muschio">Progressi</h2>
          <p class="text-sm text-testoTenue leading-snug">Il tuo obiettivo: <span id="progressi-obiettivo" class="font-semibold text-muschio"></span></p>
        </div>

        <div class="bg-white rounded-3xl p-3.5 shadow-card border border-cremaScuro/60 flex-1 flex flex-col min-h-[104px] max-h-[290px]">
          <div class="flex items-baseline justify-between shrink-0">
            <span class="text-sm font-semibold text-muschio">Questa settimana</span>
            <span id="stat-week-saved" class="font-serif text-xl font-bold text-salvia">0m</span>
          </div>
          <div id="weekly-chart" class="flex-1 min-h-0 flex items-end justify-between gap-2 px-1 mt-2"></div>
        </div>

        <div class="grid grid-cols-3 gap-2 shrink-0 text-center">
          <div class="bg-white rounded-2xl py-2.5 px-1 shadow-card"><div id="stat-total-hours" class="font-serif text-lg font-bold text-muschio leading-tight">0m</div><div class="text-[12px] text-testoTenue">in tutto</div></div>
          <div class="bg-white rounded-2xl py-2.5 px-1 shadow-card"><div id="stat-giorni-fila" class="font-serif text-lg font-bold text-muschio leading-tight">0</div><div id="stat-giorni-etichetta" class="text-[12px] text-testoTenue">giorni di fila</div></div>
          <button type="button" onclick="openHerbarium()" class="bg-white rounded-2xl py-2.5 px-1 shadow-card"><div id="stat-specie" class="font-serif text-lg font-bold text-muschio leading-tight">0</div><div id="stat-specie-etichetta" class="text-[12px] text-testoTenue">specie trovate</div></button>
        </div>

        <div class="bg-white rounded-2xl p-3 shadow-card flex items-center justify-between gap-2 shrink-0">
          <span class="text-sm font-semibold text-muschio">Come stai oggi?</span>
          <div id="umore-btns" class="flex gap-1">
            <button type="button" data-umore="Stanco" onclick="logMood(2, 'Stanco', '😴')" aria-label="Stanco" class="umore-btn w-10 h-10 rounded-xl text-xl">😴</button>
            <button type="button" data-umore="Sovraccarico" onclick="logMood(2, 'Sovraccarico', '🤯')" aria-label="Sovraccarico" class="umore-btn w-10 h-10 rounded-xl text-xl">🤯</button>
            <button type="button" data-umore="Calmo" onclick="logMood(4, 'Calmo', '😌')" aria-label="Calmo" class="umore-btn w-10 h-10 rounded-xl text-xl">😌</button>
            <button type="button" data-umore="Ispirato" onclick="logMood(5, 'Ispirato', '✨')" aria-label="Ispirato" class="umore-btn w-10 h-10 rounded-xl text-xl">✨</button>
          </div>
        </div>

        <p id="progressi-rare" class="text-sm text-testoTenue leading-snug px-1 shrink-0"></p>

        <button type="button" onclick="apriPlus()" class="bg-muschio text-crema rounded-3xl p-3.5 shadow-soft flex items-center gap-3 text-left shrink-0">
          <svg viewBox="0 0 64 64" width="58" height="58" class="shrink-0" aria-hidden="true">@@QUERCIA@@</svg>
          <span class="min-w-0 flex-1">
            <span class="block font-serif text-base font-bold leading-tight">Pianta un albero vero</span>
            <span class="block text-sm text-crema/85 leading-snug mt-0.5">Con Plus, già compreso nel prezzo. In arrivo.</span>
          </span>
          <span class="text-lg shrink-0" aria-hidden="true">›</span>
        </button>
      </section>

'''
CERCHIA='''      <section id="tab-cerchia" class="tab-view hidden flex-1 flex flex-col gap-2.5 min-h-0">
        <div class="shrink-0">
          <h2 class="font-serif text-xl font-bold text-muschio">La tua Cerchia</h2>
          <p class="text-sm text-testoTenue leading-snug">Poche persone, nessuna classifica.</p>
        </div>

        <div id="cerchia-vuota" class="flex-1 bg-white rounded-3xl shadow-card border border-cremaScuro/60 p-4 flex flex-col items-center justify-center text-center min-h-0 overflow-hidden">
          <svg viewBox="0 0 240 92" class="cerchia-disegno w-full max-w-[280px] min-h-0" aria-hidden="true"><path d="M0 82Q60 68 120 80T240 78V92H0Z" fill="#CFE0C9"/><g transform="translate(14 14)">@@QUERCIA@@</g><g transform="translate(88 14)" opacity=".38">@@ABETE@@</g><g transform="translate(162 14)" opacity=".38">@@PINO@@</g></svg>
          <h3 class="font-serif text-xl font-bold text-muschio leading-tight mt-3">Qui c’è ancora posto</h3>
          <p class="text-[15px] text-testoTenue leading-relaxed mt-1.5 max-w-[290px]">I social vanno bene, dentro limiti sani. In compagnia è più facile rispettarli: invita qualcuno a coltivare il suo bosco.</p>
        </div>

        <div id="cerchia-amici" class="hidden flex-1 bg-white rounded-3xl p-3 shadow-card border border-cremaScuro/60 flex-col min-h-0">
          <span class="text-sm font-semibold text-muschio">Amici: <span id="friends-count">0</span></span>
          <div id="friends-list" class="flex-1 flex flex-col gap-2 mt-2 overflow-y-auto min-h-0"></div>
        </div>

        <div class="flex items-center gap-3 bg-salvia/10 rounded-2xl p-3 shrink-0">
          <svg viewBox="0 0 64 64" width="44" height="44" class="shrink-0" aria-hidden="true">@@MYOSOTIS@@</svg>
          <p class="text-sm text-testoScuro leading-snug"><strong class="text-muschio">Un nontiscordardimé per tutti e due</strong> quando il tuo amico finisce la prima pausa. In arrivo.</p>
        </div>

        <div class="space-y-2 shrink-0">
          <button type="button" onclick="invitaAmico('whatsapp')" class="w-full py-3.5 rounded-2xl bg-salvia hover:bg-muschio text-crema font-semibold text-base transition">Invita su WhatsApp</button>
          <button type="button" onclick="invitaAmico('altro')" class="w-full py-3 rounded-2xl bg-cremaScuro text-muschio font-semibold text-base">Altro modo</button>
        </div>
      </section>
'''
SCUDO_APP='''        <div class="bg-white rounded-2xl p-3 shadow-card border border-cremaScuro/60 flex-1 flex flex-col justify-between min-h-0">
          <div class="flex items-center justify-between gap-2">
            <span id="scudo-totale" class="text-sm font-semibold text-muschio"></span>
            <button type="button" id="scudo-modifica-btn" onclick="modificaScudo()" class="text-sm font-semibold text-salvia bg-salvia/10 px-3 py-1.5 rounded-full shrink-0">Modifica</button>
          </div>
          <div id="monitored-apps-list" class="flex-1 flex flex-col justify-evenly my-1"></div>
        </div>

        <div class="bg-muschio text-crema rounded-2xl p-3 shadow-soft shrink-0">
          <div class="flex items-center justify-between gap-3">
            <div class="min-w-0">
              <div class="font-serif text-base font-bold leading-tight">Rifugio serale</div>
              <div id="rifugio-testo" class="text-sm text-crema/80 leading-snug"></div>
            </div>
            <button type="button" onclick="cambiaRifugio()" id="rifugio-btn" aria-pressed="false" class="px-3.5 py-2.5 rounded-xl text-crema font-semibold text-sm transition shrink-0"></button>
          </div>
          <div id="rifugio-orari" class="hidden grid-cols-2 gap-2 mt-2.5">
            <label class="text-sm text-crema/80">Dalle<input id="rifugio-dalle" type="time" onchange="salvaOrariRifugio()" class="block w-full mt-1 rounded-xl px-3 py-2 text-base text-muschio bg-crema"></label>
            <label class="text-sm text-crema/80">Alle<input id="rifugio-alle" type="time" onchange="salvaOrariRifugio()" class="block w-full mt-1 rounded-xl px-3 py-2 text-base text-muschio bg-crema"></label>
          </div>
        </div>
      </section>
'''
