import re, json, importlib.util as iu
W='/home/claude/w/'
def applica(s):
    sp=iu.spec_from_file_location('schede',W+'schede.py'); H=iu.module_from_spec(sp); sp.loader.exec_module(H)
    D=json.load(open(W+'disegni.json'))
    MY='<path d="M32 60Q30 44 20 30M32 60Q33 42 34 22M32 60Q38 46 48 34" stroke="#6A9A58" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M32 60Q20 56 17 46Q28 48 32 58ZM33 60Q44 56 48 48Q37 49 33 57Z" fill="#5C8F4C"/>'+''.join(''.join(f'<circle cx="{x+4.4*c:.1f}" cy="{y+4.4*q:.1f}" r="3.5" fill="#5E9BE0"/>' for c,q in((0,-1),(.95,-.31),(.59,.81),(-.59,.81),(-.95,-.31)))+f'<circle cx="{x}" cy="{y}" r="2" fill="#FFD84A"/>' for x,y in((19,25),(35,16),(49,29),(31,33)))
    def seg(t): return t.replace('@@QUERCIA@@',D['p4']).replace('@@ABETE@@',D['c4']).replace('@@PINO@@',D['m4']).replace('@@MYOSOTIS@@',MY)
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
    def fn(nome,nuovo):
        nonlocal s
        m=re.search(r'    (?:async )?function '+nome+r'\(.*?\n    \}\n',s,re.S); assert m,nome; s=s[:m.start()]+nuovo+s[m.end():]
    def sezione(id,nuovo):
        nonlocal s
        i=s.index(f'      <section id="{id}"'); j=s.index('      </section>\n',i)+len('      </section>\n'); s=s[:i]+nuovo+s[j:]
    # ---------- dati delle specie ----------
    i=s.index('    const BIOMES_PROGRESSION = ['); j=s.index('    const DEFAULT_STATE = {'); s=s[:i]+open(W+'biomi.js').read()+'\n'+s[j:]
    r('      streakDays: 0,\n',"      giorniBioma: {},       // minuti per giorno, solo nel bioma in corso\n      pauseDiFila: 0,        // pause intere, mai sospese né chiuse prima, una dopo l'altra\n      sorprese: {},          // specie rare trovate, es. { p7: { quando } }\n      umorePerGiorno: {},\n      rifugio: { attivo: false, dalle: '22:00', alle: '07:30' },\n      mandala: { indice: 0, colori: {}, passi: [], giroIntero: false, giorno: '', secOggi: 0 },\n")
    # ---------- intestazione: via "Salva", arriva il profilo ----------
    m=re.search(r'        <button onclick="downloadAppHTML\(\)".*?</button>\n',s,re.S); s=s.replace(m.group(0),'''        <button type="button" onclick="apriProfilo()" aria-label="Profilo e impostazioni" class="w-9 h-9 bg-white rounded-full shadow-card flex items-center justify-center text-muschio hover:bg-salvia/10 transition shrink-0">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.500-6s6.500 2 7.500 6"/></svg>
        </button>
''')
    fn('downloadAppHTML',''); fn('cycleTimePhaseManual','')
    r('''<button id="circadian-pill-btn" onclick="cycleTimePhaseManual()" title="Tocca per testare Alba, Giorno, Tramonto, Notte"
                      class="bg-white/90 backdrop-blur-md px-2 py-1 rounded-full text-[11px] font-bold text-muschio shadow-sm hover:bg-white transition truncate">
                ☀️ Giorno • 12:12
              </button>''','''<span id="circadian-pill-btn" class="bg-white/90 backdrop-blur-md px-2 py-1 rounded-full text-[11px] font-bold text-muschio shadow-sm truncate"></span>''')
    r("      if (timeOverridePhase) return timeOverridePhase;\n","      if (rifugioInCorso()) return 'notte';\n"); r("        if (!timeOverridePhase) applyCircadianAndWeather();\n","        applyCircadianAndWeather();\n"); r("    let timeOverridePhase = null;\n",""); r("    const TIME_PHASES_ORDER = ['alba', 'giorno', 'tramonto', 'notte'];\n","")
    # ---------- pagine ----------
    sezione('tab-pratiche',H.RITUALI)
    r('TAB 2: PRATICHE GUIDATE (MEDITAZIONE & RILASSAMENTO - ZERO-SCROLL)-->','RITUALI                                                           -->')
    sezione('tab-cerchia',seg(H.CERCHIA))
    i=s.index('      <!-- ================================================================= -->\n      <!-- TAB 5: BOSCHI DEGLI AMICI'); s=s[:i]+seg(H.PROGRESSI)+s[i:]
    r('TAB 5: BOSCHI DEGLI AMICI & CRESCITA (ZERO-SCROLL FIT)            -->','CERCHIA E INVITI                                                  -->')
    r('''          <div>
            <h2 class="font-serif text-xl font-bold text-muschio">Rifugio Lettura</h2>
            <p class="text-[12px] text-testoTenue">Libri e audiolibri</p>
          </div>
''','''          <button type="button" onclick="switchTab('pratiche')" class="text-sm font-semibold text-muschio bg-cremaScuro px-3.5 py-2 rounded-full shrink-0">← Rituali</button>
''')
    i=s.index('        <div class="bg-white rounded-2xl p-3 shadow-card border border-cremaScuro/60 flex-1 flex flex-col justify-between min-h-0">\n          <span class="text-[12px] font-bold uppercase tracking-wider text-testoTenue">App Monitorate'); j=s.index('      </section>\n',i)+len('      </section>\n'); s=s[:i]+H.SCUDO_APP+s[j:]
    r('<h2 class="font-serif text-xl font-bold text-muschio">Scudo Mindful</h2>','<h2 class="font-serif text-xl font-bold text-muschio">Scudo</h2>'); r("Interrompi l'automatismo prima di aprire i social.","Un respiro prima di aprire i social.")
    # ---------- barra in basso ----------
    i=s.index('      <button onclick="switchTab(\'giardino\', this)"'); j=s.index('    </nav>',i)
    s=s[:i]+''.join(f'''      <button type="button" data-tab="{t}" onclick="switchTab('{t}')" class="nav-btn {'active-nav text-salvia font-bold' if t=='giardino' else 'text-testoTenue font-medium'} flex flex-col items-center gap-0.5 py-1 px-2 rounded-xl hover:text-muschio">
        <span class="text-base leading-none">{e}</span>
        <span class="text-[12px]">{n}</span>
      </button>
''' for t,e,n in [('giardino','🌿','Bosco'),('pratiche','🧘‍♀️','Rituali'),('scudo','🛡️','Scudo'),('progressi','📈','Progressi'),('cerchia','🤝','Cerchia')])+s[j:]
    fn('switchTab',"""    // Lettura e Mandala si aprono dai Rituali e tengono accesa quella voce
    function switchTab(tabName) {
      if (tabName !== 'mandala') concludiMandala();
      document.querySelectorAll('.tab-view').forEach(sec => sec.classList.add('hidden'));
      document.getElementById(`tab-${tabName}`).classList.remove('hidden');
      const voce = tabName === 'lettura' || tabName === 'mandala' ? 'pratiche' : tabName;
      document.querySelectorAll('.nav-btn').forEach(btn => {
        const attiva = btn.dataset.tab === voce;
        ['active-nav', 'text-salvia', 'font-bold'].forEach(c => btn.classList.toggle(c, attiva));
        ['text-testoTenue', 'font-medium'].forEach(c => btn.classList.toggle(c, !attiva));
        if (attiva) btn.setAttribute('aria-current', 'page'); else btn.removeAttribute('aria-current');
      });
    }
""")
    r("switchTab('giardino', document.querySelectorAll('.nav-btn')[0]);","switchTab('giardino');")
    r("        const readingNavBtn = document.querySelectorAll('.nav-btn')[2];\n        switchTab('lettura', readingNavBtn);","        switchTab('lettura');")
    r("        const gardenNavBtn = document.querySelectorAll('.nav-btn')[0];\n        switchTab('giardino', gardenNavBtn);","        switchTab('giardino');")
    # chi inizia una pausa o un rituale chiude prima il mandala
    r("      concludiLettura();\n      stopAudiobookSpeech();\n","      concludiMandala();\n      concludiLettura();\n      stopAudiobookSpeech();\n",2)
    # ---------- finestre nuove ----------
    i=s.index('    <!-- =================================================================== -->\n    <!-- OVERLAY CARTOLINA FOTOGRAFICA'); s=s[:i]+seg(open(W+'nuovo.html').read())+s[i:]
    i=s.index('    // =========================================================================\n    // 12. GRAFICO SETTIMANALE'); s=s[:i]+open(W+'nuovo.js').read()+s[i:]
    s=s.replace('  </style>\n</head>',open(W+'nuovo.css').read()+'  </style>\n</head>',1)
    # ---------- mondi: Terra ed esopianeti ----------
    i=s.index('      <div class="flex-1 flex flex-col justify-evenly py-1 min-h-0">\n        <div>\n          <h2 class="font-serif text-lg font-bold text-muschio">7 Biomi Terrestri'); j=s.index('    <!-- =================================================================== -->\n    <!-- OVERLAY VISITA BOSCO AMICO')
    s=s[:i]+'''      <div id="vista-terra" class="flex-1 flex flex-col py-2 min-h-0">
        <h2 class="font-serif text-lg font-bold text-muschio leading-tight">7 biomi della Terra</h2>
        <p class="text-sm text-testoTenue leading-snug">Completa le ore di un bioma per aprire il successivo.</p>
        <div id="biomes-list-grid" class="flex-1 grid grid-cols-2 gap-1.5 mt-2 min-h-0"></div>
      </div>
      <div id="vista-esopianeti" class="hidden flex-1 flex-col py-2 min-h-0">
        <h2 class="font-serif text-lg font-bold text-muschio leading-tight">Esopianeti</h2>
        <p class="text-sm text-testoTenue leading-snug">I pianeti esistono davvero. La vita è immaginata da noi.</p>
        <div id="esopianeti-griglia" class="flex-1 grid grid-cols-2 grid-rows-3 gap-2 mt-2 min-h-0"></div>
      </div>
    </div>

'''+s[j:]
    r('<span class="text-[12px] font-bold uppercase tracking-wider text-terracotta">Sfide ad Ore Cumulate</span>','''<div class="bg-cremaScuro/80 p-0.5 rounded-xl flex gap-0.5">
          <button type="button" id="mondi-terra-btn" onclick="mostraMondi('terra')" class="px-3.5 py-1.5 rounded-lg text-sm font-semibold">Terra</button>
          <button type="button" id="mondi-eso-btn" onclick="mostraMondi('esopianeti')" class="px-3.5 py-1.5 rounded-lg text-sm font-semibold">Esopianeti</button>
        </div>''')
    r("      document.getElementById('biomes-modal').classList.remove('hidden');","      mostraMondi('terra');\n      document.getElementById('biomes-modal').classList.remove('hidden');")
    # ---------- disegni al posto delle faccine ----------
    r("""      document.getElementById('detail-modal-icon').textContent = sp.icon;
      document.getElementById('detail-modal-title').textContent = sp.name;
      document.getElementById('detail-modal-time').textContent = `Sbloccato a ${formatMinutes(sp.reqMinutes)}${sblocco ? ` • ${sblocco.quando}` : ''}`;
      document.getElementById('detail-modal-origin').textContent = `${sblocco ? `${sblocco.tag} • ` : ''}Habitat: ${biome.name}`;""","""      const rara = appState.sorprese[sp.id];
      document.getElementById('detail-modal-icon').innerHTML = disegnoSpecie(sp, 84);
      document.getElementById('detail-modal-title').textContent = sp.name;
      document.getElementById('detail-modal-sci').textContent = sp.sci;
      document.getElementById('detail-modal-time').textContent = rara ? `Vista il ${rara.quando}` : sblocco ? `${sblocco.tag} • ${sblocco.quando}` : `Arriva a ${formatMinutes(sp.reqMinutes)} di pausa`;
      document.getElementById('detail-modal-origin').textContent = biome.luogo;""")
    r('`${sp.stage} • Liv. ${biome.level}`','`${sp.stage} • ${biome.name}`')
    i=s.index('        <div class="flex items-center gap-3">\n          <div id="detail-modal-icon"'); j=s.index('        <button onclick="closePlantDetail()" class="w-full',i)
    s=s[:i]+'''        <div class="flex items-center gap-3">
          <div id="detail-modal-icon" class="w-24 h-24 rounded-2xl bg-white shadow-card flex items-center justify-center shrink-0"></div>
          <div class="min-w-0">
            <h3 id="detail-modal-title" class="font-serif text-lg font-bold text-muschio leading-tight"></h3>
            <p id="detail-modal-sci" class="text-sm italic text-testoTenue leading-snug mt-0.5"></p>
          </div>
        </div>
        <p id="detail-modal-bio" class="text-[15px] text-testoScuro leading-relaxed"></p>
        <div class="bg-white p-3 rounded-2xl shadow-card">
          <p class="text-sm text-testoTenue leading-snug">Vive qui: <strong id="detail-modal-origin" class="text-muschio"></strong></p>
          <p id="detail-modal-time" class="text-sm text-testoTenue leading-snug mt-1"></p>
        </div>
'''+s[j:]
    r('Chiudi Scheda','Chiudi')
    # erbario
    r('<span class="text-lg leading-none">${sp.icon}</span>','${disegnoSpecie(sp, 46)}',2)
    s=s.replace('<div class="text-[11px] text-testoTenue leading-tight line-clamp-2 mt-0.5">${sp.bio}</div>','<div class="text-[11px] italic text-testoTenue leading-tight truncate mt-0.5">${sp.sci}</div>')
    r('`Traguardo: ${formatMinutes(biome.targetMinutes)} • ${biome.hint}`','`${biome.luogo} • ${formatMinutes(biome.targetMinutes)}`')
    r('Erbario & Fauna Reale','Erbario')
    r('      <div id="herbarium-footer"','      <div id="herbarium-rare" class="hidden grid-cols-2 gap-2 pb-1.5 shrink-0"></div>\n\n      <div id="herbarium-footer"')
    r("      const footer = document.getElementById('herbarium-footer');","""      // Le caselle rare compaiono solo dopo aver trovato la prima
      const rareEl = document.getElementById('herbarium-rare');
      const mostraRare = Object.keys(appState.sorprese).length > 0;
      rareEl.classList.toggle('hidden', !mostraRare);
      rareEl.classList.toggle('grid', mostraRare);
      rareEl.innerHTML = biome.rare.map(sp => appState.sorprese[sp.id]
        ? `<button type="button" onclick="openSpeciesDetailFromHerbarium(${herbariumSelectedBiomeIdx}, '${sp.id}')" class="p-2 rounded-2xl bg-muschio text-crema flex items-center gap-2 text-left min-w-0">${disegnoSpecie(sp, 40)}<span class="min-w-0"><span class="block text-[13px] font-bold leading-tight">${sp.name}</span><span class="block text-[11px] text-terracottaChiaro">${sp.kind === 'flora' ? 'Pianta rara' : 'Animale raro'}</span></span></button>`
        : `<div class="p-2 rounded-2xl border-2 border-dashed border-salvia/40 flex items-center gap-2 min-w-0"><span class="w-10 h-10 grid place-items-center font-serif text-2xl font-bold text-salvia/60 shrink-0">?</span><span class="text-[12px] text-testoTenue leading-tight">Qualcuno si nasconde qui</span></div>`).join('');
      const footer = document.getElementById('herbarium-footer');""")
    r("      const sp = biome.species.find(s => s.id === speciesId);","      const sp = [...biome.species, ...biome.rare].find(s => s.id === speciesId);",2)
    # scena del bosco
    fn('buildFloraSVGMarkup','''    function buildFloraSVGMarkup(sp, idx, isNew, interactive) {
      const animClass = isNew ? 'plant-new' : sp.vola ? 'butterfly-fly' : 'plant-sway';
      const delayStyle = isNew ? '' : `style="animation-delay: ${(idx * 0.4) % 3}s"`;
      const clickAttr = interactive ? `onclick="inspectSpeciesInGarden('${sp.id}')" style="cursor:pointer;"` : '';
      return `
        <g ${clickAttr} transform="translate(${sp.x}, ${sp.y})">
          <g class="${animClass}" ${delayStyle}><g transform="scale(${sp.dim}) translate(-32 ${sp.vola ? -32 : -60})">${DISEGNI[sp.id] || ''}</g></g>
        </g>
      `;
    }
''')
    i=s.index("      const unlocked = getUnlockedSpeciesForBiome(appState.currentBiomeIndex);\n\n      unlocked.forEach((sp, idx) => {"); j=s.index('    function updateInspectorBar(sp)')
    s=s[:i]+"""      const biome = BIOMES_PROGRESSION[appState.currentBiomeIndex] || BIOMES_PROGRESSION[0];
      const presenti = [...getUnlockedSpeciesForBiome(appState.currentBiomeIndex), ...biome.rare.filter(sp => appState.sorprese[sp.id])];

      // Prima gli alberi, che stanno dietro
      presenti.sort((a, b) => b.dim - a.dim).forEach((sp, idx) => {
        (sp.kind === 'flora' ? floraLayer : faunaLayer).insertAdjacentHTML('beforeend', buildFloraSVGMarkup(sp, idx, newlyUnlockedId === sp.id, true));
      });
    }

"""+s[j:]
    r('<span class="font-bold text-muschio">${sp.icon} ${sp.name}:</span>','<span class="font-bold text-muschio">${sp.name}:</span>')
    r("showToast(`Nuova specie nell'Erbario: ${lastNew.icon} ${lastNew.name}!`, lastNew.icon);","showToast(`Nuova specie nell’Erbario: ${lastNew.name}`, lastNew.kind === 'fauna' ? '🐾' : '🌿');")
    # ---------- cartolina ----------
    i=s.index('      speciesList.forEach(sp => {\n        const px'); j=s.index("      ctx.fillStyle = 'rgba(44, 66, 51, 0.85)';",i)
    s=s[:i]+"""      const presenti = [...speciesList, ...biome.rare.filter(sp => appState.sorprese[sp.id])].sort((a, b) => b.dim - a.dim);
      const immagini = await Promise.all(presenti.map(sp => immagineDaSvg(DISEGNI[sp.id], '0 0 64 64', 256, 256)));
      if (disegnoInCorso !== cartolinaDisegno) return;
      presenti.forEach((sp, i) => {
        const lato = 64 * sp.dim * scaleX;
        ctx.drawImage(immagini[i], sp.x * scaleX - lato / 2, sp.y * scaleY - lato * (sp.vola ? 0.5 : 60 / 64), lato, lato);
      });

"""+s[j:]
    r("    function renderPostcardOnCanvas(biome, speciesList) {\n","    let cartolinaDisegno = 0;\n    let cartolinaBioma = null;\n    let cartolinaCompleta = false;\n\n    async function renderPostcardOnCanvas(biome, speciesList) {\n      const disegnoInCorso = ++cartolinaDisegno;\n")
    r("""      const speciesToDraw = customSnapshot
        ? customSnapshot.speciesSnapshot
        : getUnlockedSpeciesForBiome(appState.currentBiomeIndex);
""","""      const speciesToDraw = customSnapshot ? biome.species : getUnlockedSpeciesForBiome(appState.currentBiomeIndex);
      cartolinaBioma = biome;
      cartolinaCompleta = Boolean(customSnapshot) || isLevelUpCelebration;
""")
    r(",\n            speciesSnapshot: JSON.parse(JSON.stringify(activeBiome.species))","")
    r("`Hai accumulato ${formatMinutes(biome.targetMinutes)} di quiete e rigenerato tutte le 6 specie reali!`","`${formatMinutes(biome.targetMinutes)} lontano dal telefono: il bioma è completo.`"); r("'Cartolina fotografica del tuo ecosistema in costruzione.'","customSnapshot ? 'La cartolina del bioma che hai completato.' : 'La cartolina del tuo bioma, per ora.'")
    r(' • Sereno v1.0 • ${dateStr}',' • Sereno • ${dateStr}')
    fn('downloadPostcardPNG',"""    function downloadPostcardPNG() {
      scaricaCanvas(document.getElementById('postcard-canvas'), `sereno-${cartolinaBioma.id}.png`);
      showToast('Cartolina scaricata sul telefono', '✅');
    }
""")
    fn('sharePostcardResult',"""    function sharePostcardResult() {
      condividiCanvas(document.getElementById('postcard-canvas'), `sereno-${cartolinaBioma.id}.png`, cartolinaCompleta
        ? `Ho completato "${cartolinaBioma.name}" su Sereno: ${formatMinutes(cartolinaBioma.targetMinutes)} lontano dal telefono 🌱`
        : `Il mio bosco su Sereno sta crescendo: ${cartolinaBioma.name} 🌱`);
    }
""")
    r('Scarica Foto (PNG)','Scarica'); r('Condividi Risultato','Condividi')
    r("<span class=\"text-[12px] font-bold uppercase tracking-widest text-terracottaChiaro\">Ecosistema Completato!</span>","<span class=\"text-sm font-semibold text-terracottaChiaro\">La tua cartolina</span>")
    # ---------- regole delle specie rare ----------
    r("          appState.minutiPerGiorno[chiave] = (appState.minutiPerGiorno[chiave] || 0) + quota;\n","          appState.minutiPerGiorno[chiave] = (appState.minutiPerGiorno[chiave] || 0) + quota;\n          appState.giorniBioma[chiave] = (appState.giorniBioma[chiave] || 0) + quota;\n")
    r("      saveState();\n      checkHabitatCompletion();\n","      saveState();\n      controllaRare(fineMs);\n      checkHabitatCompletion();\n")
    r("      appState.biomeMinutesAccumulated = 0;\n      appState.selectedSpeciesId = null;\n","      appState.biomeMinutesAccumulated = 0;\n      appState.giorniBioma = {};\n      appState.pauseDiFila = 0;\n      appState.selectedSpeciesId = null;\n")
    r("    let pausaGiaFattaMs = 0;   // tempo fatto prima dell'ultima sospensione\n","    let pausaGiaFattaMs = 0;   // tempo fatto prima dell'ultima sospensione\n    let pausaMaiSospesa = true;\n")
    r("ripresaAlle: pausaRipresaAlle, inCorso: isTimerRunning }","ripresaAlle: pausaRipresaAlle, inCorso: isTimerRunning, maiSospesa: pausaMaiSospesa }")
    r("      isTimerRunning = p.inCorso;\n","      isTimerRunning = p.inCorso;\n      pausaMaiSospesa = p.maiSospesa !== false;\n")
    r("      pausaRipresaAlle = Date.now();\n      pausaAperta = true;\n","      pausaRipresaAlle = Date.now();\n      pausaMaiSospesa = true;\n      pausaAperta = true;\n")
    r("        pausaGiaFattaMs = pausaTrascorsaMs();\n        isTimerRunning = false;\n","        pausaGiaFattaMs = pausaTrascorsaMs();\n        isTimerRunning = false;\n        pausaMaiSospesa = false;\n")
    r("      const fattoMs = pausaTrascorsaMs();\n","      const fattoMs = pausaTrascorsaMs();\n      const intera = pausaMaiSospesa && fattoMs >= timerSeconds * 1000;\n      if (!intera) appState.pauseDiFila = 0;\n      else if (timerSeconds >= RARE_PAUSA_MINIMA * 60) appState.pauseDiFila += 1;\n")
    r("    function cancelActiveSession() {\n","    function cancelActiveSession() {\n      appState.pauseDiFila = 0;\n")
    # ---------- progressi ----------
    r("      document.getElementById('book-pages-count').textContent = appState.bookPagesRead;\n    }","      document.getElementById('book-pages-count').textContent = appState.bookPagesRead;\n      mostraProgressi();\n    }")
    fn('logMood',"""    function logMood(score, label, emoji) {
      appState.currentMood = { score, label, emoji };
      appState.umorePerGiorno[chiaveGiorno()] = label;
      saveState();
      mostraProgressi();
      showToast(`Segnato: oggi ti senti ${label.toLowerCase()}`, emoji);
    }
""")
    r("        appState.currentMood = selectedMoodTemp;\n","        appState.currentMood = selectedMoodTemp;\n        appState.umorePerGiorno[chiaveGiorno()] = selectedMoodTemp.label;\n")
    # le domande riaperte dal Profilo mostrano le scelte fatte
    r("      updateAllUI();\n      showToast('Benvenuto in Sereno v1.0! Inizia dalla Pianura Fertile 🌱');","      updateAllUI();\n      renderMonitoredApps();\n      showToast(giaFatto ? 'Scelte aggiornate' : 'Benvenuto in Sereno! Inizia dalla Pianura Fertile', '🌱');")
    r("    function completeOnboarding(skipped) {\n","    function completeOnboarding(skipped) {\n      const giaFatto = appState.onboardingCompleted;\n")
    fn('reopenOnboarding',"""    function reopenOnboarding() {
      const obiettivo = [...document.querySelectorAll('.goal-btn')].find(b => b.getAttribute('onclick').includes(`'${appState.goal}'`));
      if (obiettivo) selectGoal(obiettivo, appState.goal);
      const limite = Math.min(120, appState.dailyLimitMinutes);
      document.getElementById('onboarding-limit-slider').value = limite;
      document.getElementById('onboarding-limit-label').textContent = `${limite} min`;
      document.getElementById('onboarding-inizia').textContent = 'Salva le scelte';
      document.getElementById('onboarding-salta').textContent = 'Annulla';
      document.getElementById('onboarding-overlay').classList.remove('hidden');
    }
""")
    r('<button onclick="completeOnboarding(true)" class="','<button id="onboarding-salta" onclick="completeOnboarding(true)" class="'); r('<button onclick="completeOnboarding(false)" class="','<button id="onboarding-inizia" onclick="completeOnboarding(false)" class="')
    # ---------- cerchia ----------
    i=s.index("      document.getElementById('friends-hint').classList"); j=s.index("      appState.friends.forEach(friend => {",i)
    s=s[:i]+"""      const vuota = appState.friends.length === 0;
      document.getElementById('cerchia-vuota').classList.toggle('hidden', !vuota);
      document.getElementById('cerchia-vuota').classList.toggle('flex', vuota);
      document.getElementById('cerchia-amici').classList.toggle('hidden', vuota);
      document.getElementById('cerchia-amici').classList.toggle('flex', !vuota);

"""+s[j:]
    # ---------- scudo ----------
    i=s.index("      appState.monitoredApps.forEach(app => {\n        const pct"); j=s.index("    function toggleShieldMaster(",i)
    s=s[:i]+"""      appState.monitoredApps.forEach(app => {
        const pct = Math.min(100, Math.round((app.used / app.limit) * 100));
        const row = document.createElement('div');
        row.className = 'flex items-center justify-between gap-2 py-0.5';
        row.innerHTML = `
          <div class="app-barra flex items-center gap-2.5 flex-1 min-w-0 transition-opacity ${app.active ? '' : 'opacity-40'}">
            <span class="text-base">${app.icon}</span>
            <div class="flex-1 min-w-0">
              <div class="flex justify-between gap-1 text-[13px] font-semibold text-muschio">
                <span class="truncate">${app.name}</span>
                <span class="text-testoTenue shrink-0">${app.active ? `${scudoInModifica ? '' : `${app.used}/`}${app.limit}m` : 'libera'}</span>
              </div>
              <div class="w-full h-1.5 bg-cremaScuro rounded-full mt-1 overflow-hidden">
                <div class="h-full rounded-full ${pct >= 90 ? 'bg-terracotta' : 'bg-salvia'}" style="width: ${pct}%"></div>
              </div>
            </div>
          </div>
          ${scudoInModifica ? `
          <span class="flex gap-1 shrink-0">
            <button type="button" onclick="cambiaLimiteApp('${app.id}', -5)" aria-label="${app.name}: 5 minuti in meno" class="w-10 h-10 rounded-full bg-cremaScuro text-muschio text-lg font-bold">−</button>
            <button type="button" onclick="cambiaLimiteApp('${app.id}', 5)" aria-label="${app.name}: 5 minuti in più" class="w-10 h-10 rounded-full bg-cremaScuro text-muschio text-lg font-bold">+</button>
            <button type="button" onclick="cambiaProtezioneApp('${app.id}')" aria-pressed="${app.active}" aria-label="Scudo su ${app.name}" class="w-10 h-10 rounded-full text-base ${app.active ? 'bg-salvia' : 'bg-cremaScuro opacity-60'}">🛡️</button>
          </span>` : `
          <button type="button" onclick="triggerMindfulShield('${app.id}')" class="px-2.5 py-1.5 rounded-lg bg-cremaScuro/80 hover:bg-salvia hover:text-crema text-[12px] font-bold text-muschio transition shrink-0">Prova</button>`}
        `;
        listEl.appendChild(row);
      });
      document.getElementById('scudo-totale').textContent = `Oggi ${minutiSocialOggi()} di ${appState.dailyLimitMinutes} min`;
      document.getElementById('scudo-modifica-btn').textContent = scudoInModifica ? 'Fatto' : 'Modifica';
      mostraRifugio();
      mostraStatoScudo();
    }

"""+s[j:]
    r("      document.querySelectorAll('#monitored-apps-list .app-barra').forEach(el => el.classList.toggle('opacity-40', !appState.scudoAttivo));","      document.querySelectorAll('#monitored-apps-list .app-barra').forEach((el, i) => el.classList.toggle('opacity-40', !appState.scudoAttivo || !appState.monitoredApps[i].active));")
    r("      if (!appState.scudoAttivo) {\n","      if (!target.active) {\n        showToast(`${target.name} è libera: si aprirebbe subito`, target.icon);\n        return;\n      }\n      if (!appState.scudoAttivo) {\n")
    r("      document.getElementById('shield-dynamic-sub').textContent = prompt.sub;\n","""      // Oltre i limiti scelti, o nelle ore del Rifugio, il respiro dura il doppio
      const oltreTotale = minutiSocialOggi() >= appState.dailyLimitMinutes;
      const oltreApp = target.used >= target.limit;
      const serale = rifugioInCorso();
      document.getElementById('shield-dynamic-sub').textContent = oltreTotale
        ? `Hai già usato i ${appState.dailyLimitMinutes} minuti che ti eri dato per oggi.`
        : oltreApp ? `Hai già usato i ${target.limit} minuti che ti eri dato per ${target.name}.`
        : serale ? 'È l’ora del Rifugio serale: il telefono può aspettare domani.' : prompt.sub;
""")
    r("      let sec = 5;\n","      let sec = oltreTotale || oltreApp || serale ? 10 : 5;\n      const meta = Math.ceil(sec / 2);\n"); r("if (sec <= 2) breathLabel","if (sec < meta) breathLabel")
    r("          activeShieldApp.used = Math.min(activeShieldApp.limit + 10, activeShieldApp.used + 5);","          activeShieldApp.used += 5;")
    fn('activateSleepMode','')
    # ---------- testi ----------
    r("title: 'Body Scan & Rilascio Occhi'","title: 'Riposo di occhi e corpo'"); r("title: 'Ancoraggio al Respiro'","title: 'Ancoraggio al respiro'"); r("title: 'Radicamento nel Bosco'","title: 'Radicamento nel bosco'")
    r("🍃</div>\n          <span class=\"font-serif font-semibold text-base text-muschio\">Sereno <span class=\"text-[12px] font-sans font-bold text-terracotta\">v1.0</span></span>","🍃</div>\n          <span class=\"font-serif font-semibold text-base text-muschio\">Sereno</span>")
    r("""    function renderWeeklyChart() {""","""    function renderWeeklyChart() {""")
    return s
