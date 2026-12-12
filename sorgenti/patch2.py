import re
def applica(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
    def fn(nome,nuovo):
        nonlocal s
        m=re.findall(r"    function "+nome+r"\(.*?\n    \}\n",s,re.S); assert len(m)==1,(nome,len(m)); s=s.replace(m[0],nuovo.strip('\n')+'\n')
    def costante(nome,nuovo,fine):
        nonlocal s
        i=s.index(f'    const {nome} = '); j=s.index(fine,i)+len(fine); s=s[:i]+nuovo.strip('\n')+s[j:]

    # ---------- 5. Si parte da zero ----------
    r("biomeMinutesAccumulated: 90, // 1h 30m iniziali nella Liv. 1 Pianura Fertile\n      totalHistoricalMinutes: 90,\n      totalSavedWeek: 400,\n      streakDays: 5,\n      interceptionsToday: 7,\n      bookPagesRead: 84,",
      "biomeMinutesAccumulated: 0,\n      totalHistoricalMinutes: 0,\n      secondiResidui: 0,     // secondi reali non ancora arrivati a un minuto intero\n      minutiPerGiorno: {},   // es. { '2026-12-07': 25 }\n      sblocchiSpecie: {},    // quando e con quale pausa è arrivata ogni specie\n      streakDays: 0,\n      interceptionsToday: 0,\n      giornoScudo: '',\n      bookPagesRead: 0,")
    r("selectedSpeciesId: 'p2',\n      lastUnlockMeta: { tag: '📖 Lettura', time: '12:00' },","selectedSpeciesId: null,")
    for a in ['18','15','9','12']: r(f"used: {a}, active",f"used: 0, active")
    i=s.index("      friends: [\n"); j=s.index("    };\n",i); s=s[:i]+"      friends: []\n"+s[j:]
    s=s.replace("'sereno_v1_0_final'","'sereno_v1_0_da_zero'")
    r("return { ...DEFAULT_STATE, ...parsed };","return { ...JSON.parse(JSON.stringify(DEFAULT_STATE)), ...parsed };")
    r('<span id="biome-species-counter">2</span>','<span id="biome-species-counter">0</span>'); r('>1h 30m / 4h<','>0m / 4h<')
    r('Scoperta bioma: 38% completato','Scoperta bioma: 0%'); r('style="width: 38%"','style="width: 0%"')
    r('>2/6 scoperte<','>0/6 scoperte<'); r('<span id="shield-interceptions-count">7</span>','<span id="shield-interceptions-count">0</span>')
    r('<span id="book-pages-count">84</span>','<span id="book-pages-count">0</span>'); r('class="text-salvia">6h 40m</span> (<span id="stat-total-hours">1h 30m</span>','class="text-salvia">0m</span> (<span id="stat-total-hours">0m</span>')
    r('<span class="font-bold text-salvia">Tarassaco Comune:</span> <span class="text-testoTenue">Tocca un elemento o premi Info</span>','<span class="font-bold text-salvia">Terreno Vergine:</span> <span class="text-testoTenue">Accumula pause per far nascere la 1ª specie</span>')
    r("Math.min(100, Math.max(4, Math.round((accMins / activeBiome.targetMinutes) * 100)))","Math.min(100, Math.round((accMins / activeBiome.targetMinutes) * 100))")
    r('>Amici Connessi (3)</span>','>Amici Connessi (<span id="friends-count">0</span>)</span>'); r('<span class="text-[10px] text-testoTenue">Tocca "Visita Bosco"</span>','<span id="friends-hint" class="hidden text-[10px] text-testoTenue">Tocca "Visita Bosco"</span>')
    r("      container.innerHTML = '';\n\n      appState.friends.forEach","""      container.innerHTML = '';
      document.getElementById('friends-count').textContent = appState.friends.length;
      document.getElementById('friends-hint').classList.toggle('hidden', appState.friends.length === 0);
      if (appState.friends.length === 0) {
        container.innerHTML = `
          <div class="text-center px-4">
            <p class="font-serif text-base font-bold text-muschio">Nessun amico, per ora</p>
            <p class="text-xs text-testoTenue mt-1 leading-relaxed">Qui vedrai i boschi delle persone che inviti. Gli inviti non sono ancora attivi.</p>
          </div>
        `;
        return;
      }

      appState.friends.forEach""")
    fn('showSpeciesModal',"""
    function showSpeciesModal(biome, sp) {
      const sblocco = appState.sblocchiSpecie[`${biome.level}-${sp.id}`];
      document.getElementById('detail-modal-stage').textContent = `${sp.stage} • Liv. ${biome.level}`;
      document.getElementById('detail-modal-icon').textContent = sp.icon;
      document.getElementById('detail-modal-title').textContent = sp.name;
      document.getElementById('detail-modal-time').textContent = `Sbloccato a ${formatMinutes(sp.reqMinutes)}${sblocco ? ` • ${sblocco.quando}` : ''}`;
      document.getElementById('detail-modal-origin').textContent = `${sblocco ? `${sblocco.tag} • ` : ''}Habitat: ${biome.name}`;
      document.getElementById('detail-modal-bio').textContent = sp.bio;
      document.getElementById('plant-detail-modal').classList.remove('hidden');
    }""")

    # ---------- 6. Giorni e settimana veri ----------
    r("    function getUnlockedSpeciesForBiome(","""    // Giorno locale nel formato AAAA-MM-GG
    function chiaveGiorno(data = new Date()) {
      return `${data.getFullYear()}-${String(data.getMonth() + 1).padStart(2, '0')}-${String(data.getDate()).padStart(2, '0')}`;
    }

    // I 7 giorni della settimana in corso, da lunedì a domenica, con i minuti reali
    function settimanaInCorso() {
      const oggi = new Date();
      const lunedi = new Date(oggi.getFullYear(), oggi.getMonth(), oggi.getDate() - ((oggi.getDay() + 6) % 7));
      return ['Lun', 'Mar', 'Mer', 'Gio', 'Ven', 'Sab', 'Dom'].map((nome, i) => {
        const data = new Date(lunedi.getFullYear(), lunedi.getMonth(), lunedi.getDate() + i);
        const chiave = chiaveGiorno(data);
        return { nome, minuti: appState.minutiPerGiorno[chiave] || 0, oggi: chiave === chiaveGiorno(oggi) };
      });
    }

    // Assegna i minuti ai giorni giusti, anche se la pausa passa la mezzanotte
    function registraMinutiNeiGiorni(minuti, fineMs) {
      let restanti = minuti;
      let fine = new Date(fineMs);
      while (restanti > 0) {
        const mezzanotte = new Date(fine.getFullYear(), fine.getMonth(), fine.getDate());
        const disponibili = Math.round((fine - mezzanotte) / 60000);
        const quota = Math.min(restanti, Math.max(disponibili, 0));
        if (quota > 0) {
          const chiave = chiaveGiorno(fine);
          appState.minutiPerGiorno[chiave] = (appState.minutiPerGiorno[chiave] || 0) + quota;
          restanti -= quota;
        }
        fine = new Date(mezzanotte.getTime() - 1);
      }
    }

    // I contatori dello Scudo valgono per un solo giorno
    function azzeraScudoSeNuovoGiorno() {
      const oggi = chiaveGiorno();
      if (appState.giornoScudo === oggi) return;
      appState.giornoScudo = oggi;
      appState.interceptionsToday = 0;
      appState.monitoredApps.forEach(app => { app.used = 0; });
    }

    function getUnlockedSpeciesForBiome(""")
    r("    function updateAllUI() {\n","    function updateAllUI() {\n      azzeraScudoSeNuovoGiorno();\n")
    r("formatMinutes(appState.totalSavedWeek)","formatMinutes(settimanaInCorso().reduce((somma, g) => somma + g.minuti, 0))")
    r("        if (!timeOverridePhase) applyCircadianAndWeather();\n      }, 30000);","        if (!timeOverridePhase) applyCircadianAndWeather();\n        updateAllUI();\n        renderMonitoredApps();\n        renderWeeklyChart();\n      }, 30000);")
    # l'azzeramento deve avvenire prima di disegnare le app
    r("      renderGardenAndFauna();\n      renderMonitoredApps();\n      renderFriendsList();","      azzeraScudoSeNuovoGiorno();\n      renderGardenAndFauna();\n      renderMonitoredApps();\n      renderFriendsList();")
    fn('renderWeeklyChart',"""
    function renderWeeklyChart() {
      const chart = document.getElementById('weekly-chart');
      chart.innerHTML = '';
      const giorni = settimanaInCorso();
      const maxVal = Math.max(...giorni.map(g => g.minuti), 60);

      giorni.forEach(g => {
        const altezza = g.minuti > 0 ? `${Math.max(8, Math.round((g.minuti / maxVal) * 100))}%` : '2px';
        const colore = g.minuti === 0 ? 'bg-cremaScuro' : g.oggi ? 'bg-terracotta' : 'bg-salvia/70';
        const barWrap = document.createElement('div');
        barWrap.className = 'flex-1 flex flex-col items-center gap-1 h-full';
        barWrap.title = `${g.nome}: ${formatMinutes(g.minuti)}`;
        barWrap.innerHTML = `
          <div class="flex-1 w-full flex items-end justify-center min-h-0"><div class="w-full max-w-[22px] rounded-t-md ${colore}" style="height: ${altezza}"></div></div>
          <span class="text-[9px] font-bold ${g.oggi ? 'text-terracotta' : 'text-testoTenue'}">${g.nome}</span>
        `;
        chart.appendChild(barWrap);
      });
    }""")

    # ---------- Accredito: solo tempo reale ----------
    fn('addPauseMinutesToBiome',"""
    // Accredita il tempo davvero trascorso. I secondi che non arrivano a un minuto
    // restano da parte e si sommano alla volta successiva.
    function accreditaSecondi(secondi, etichetta, fineMs = Date.now()) {
      const reali = Math.max(0, Math.floor(secondi));
      if (reali === 0) return;
      const totale = (appState.secondiResidui || 0) + reali;
      appState.secondiResidui = totale % 60;
      addPauseMinutesToBiome(Math.floor(totale / 60), etichetta, formatSecondi(reali), fineMs);
    }

    // Lettura, ascolto e pratiche fatti durante una pausa sono già nel tempo della pausa
    function accreditaAttivita(secondi, etichetta, fineMs = Date.now()) {
      if (Math.floor(secondi) <= 0) return;
      if (pausaAperta) {
        showToast(`${etichetta}: tempo già contato nella pausa in corso`);
        return;
      }
      accreditaSecondi(secondi, etichetta, fineMs);
    }

    function formatSecondi(secondi) {
      if (secondi < 60) return `${secondi} sec`;
      const resto = secondi % 60;
      return resto && secondi < 3600 ? `${Math.floor(secondi / 60)}m ${resto}s` : formatMinutes(Math.floor(secondi / 60));
    }

    function addPauseMinutesToBiome(minutesToAdd, reasonLabel = '', durataTesto = formatMinutes(minutesToAdd), fineMs = Date.now()) {
      const prevUnlockedIds = getUnlockedSpeciesForBiome(appState.currentBiomeIndex).map(s => s.id);
      const now = new Date(fineMs);

      appState.biomeMinutesAccumulated += minutesToAdd;
      appState.totalHistoricalMinutes = (appState.totalHistoricalMinutes || 0) + minutesToAdd;
      registraMinutiNeiGiorni(minutesToAdd, fineMs);

      const nowUnlocked = getUnlockedSpeciesForBiome(appState.currentBiomeIndex);
      const newlyUnlocked = nowUnlocked.filter(s => !prevUnlockedIds.includes(s.id));
      const livello = (BIOMES_PROGRESSION[appState.currentBiomeIndex] || BIOMES_PROGRESSION[0]).level;
      const quando = `${now.toLocaleDateString('it-IT', { day: 'numeric', month: 'short' })}, ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}`;
      newlyUnlocked.forEach(s => { appState.sblocchiSpecie[`${livello}-${s.id}`] = { tag: reasonLabel || '🌱 Pausa', quando }; });

      updateAllUI();
      renderWeeklyChart();
      renderGardenAndFauna(newlyUnlocked.length > 0 ? newlyUnlocked[newlyUnlocked.length - 1].id : null);

      if (newlyUnlocked.length > 0) {
        const lastNew = newlyUnlocked[newlyUnlocked.length - 1];
        appState.selectedSpeciesId = lastNew.id;
        updateInspectorBar(lastNew);
        playChimeFeedback(587);
        showToast(`Nuova specie nell'Erbario: ${lastNew.icon} ${lastNew.name}!`, lastNew.icon);
      } else if (reasonLabel) {
        playChimeFeedback(528);
        showToast(`+${durataTesto} [${reasonLabel}] aggiunti al bosco 🌿`);
      }

      saveState();
      checkHabitatCompletion();
    }""")

    # ---------- 1. Pausa: conta l'orologio, non i tocchi ----------
    r("    let isTimerRunning = false;\n","""    let isTimerRunning = false;
    let pausaAperta = false;   // vero dall'avvio alla fine, anche se è sospesa
    let pausaRipresaAlle = 0;  // quando il conteggio è partito o ripartito
    let pausaGiaFattaMs = 0;   // tempo fatto prima dell'ultima sospensione

    function pausaTrascorsaMs() {
      const inCorso = isTimerRunning ? Math.max(0, Date.now() - pausaRipresaAlle) : 0;
      return Math.min(timerSeconds * 1000, pausaGiaFattaMs + inCorso);
    }

    function aggiornaPausa() {
      if (!pausaAperta || !isTimerRunning) return;
      remainingSeconds = Math.ceil((timerSeconds * 1000 - pausaTrascorsaMs()) / 1000);
      updateTimerDisplays();
      if (remainingSeconds <= 0) completeActiveSessionNow();
    }

    // Al ritorno nell'app il tempo si riallinea subito
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) return;
      aggiornaPausa();
      aggiornaPratica();
    });
""")
    r("      remainingSeconds = selectedDurationMinutes * 60;\n      timerSeconds = remainingSeconds;\n      isTimerRunning = true;\n","      concludiLettura();\n      stopAudiobookSpeech();\n      remainingSeconds = selectedDurationMinutes * 60;\n      timerSeconds = remainingSeconds;\n      pausaGiaFattaMs = 0;\n      pausaRipresaAlle = Date.now();\n      pausaAperta = true;\n      isTimerRunning = true;\n")
    r("""      timerInterval = setInterval(() => {
        if (!isTimerRunning) return;
        remainingSeconds--;
        updateTimerDisplays();

        if (remainingSeconds <= 0) {
          completeActiveSessionNow();
        }
      }, 1000);""","      timerInterval = setInterval(aggiornaPausa, 1000);")
    fn('togglePauseResumeActive',"""
    function togglePauseResumeActive() {
      if (isTimerRunning) {
        pausaGiaFattaMs = pausaTrascorsaMs();
        isTimerRunning = false;
      } else {
        pausaRipresaAlle = Date.now();
        isTimerRunning = true;
      }
      document.getElementById('active-pause-resume-btn').textContent = isTimerRunning ? '⏸' : '▶';
    }""")
    fn('completeActiveSessionNow',"""
    // Accredita solo il tempo fatto, sia a fine pausa sia con "Finisci"
    function completeActiveSessionNow() {
      const fattoMs = pausaTrascorsaMs();
      const fineMs = isTimerRunning ? Math.min(Date.now(), pausaRipresaAlle + timerSeconds * 1000 - pausaGiaFattaMs) : Date.now();
      clearInterval(timerInterval);
      isTimerRunning = false;
      pausaAperta = false;
      setAccordionLayoutMode(false); // Torna al Selettore espanso

      const tagLabel = appState.activeTag ? `${appState.activeTag.emoji} ${appState.activeTag.label}` : 'Pausa Consapevole';
      accreditaSecondi(fattoMs / 1000, tagLabel, fineMs);
    }""")
    r("      clearInterval(timerInterval);\n      isTimerRunning = false;\n      remainingSeconds = timerSeconds;","      clearInterval(timerInterval);\n      isTimerRunning = false;\n      pausaAperta = false;\n      remainingSeconds = timerSeconds;")
    r("showToast('Pausa interrotta, tornato al selettore', '↺');","showToast('Pausa annullata: il tempo non è stato contato', '↺');")

    # ---------- 2. Pratiche: durata vera, istruzioni complete ----------
    costante('GUIDED_PRACTICES',open('/home/claude/w/pratiche.js',encoding='utf8').read(),'\n    };')
    r("    let guidedRemaining = 0;\n","    let guidedRemaining = 0;\n    let praticaRipresaAlle = 0;\n    let praticaGiaFattaMs = 0;\n")
    r("      guidedRemaining = p.durationSec;\n      isGuidedPaused = false;\n","      concludiLettura();\n      stopAudiobookSpeech();\n      guidedRemaining = p.durationSec;\n      praticaGiaFattaMs = 0;\n      praticaRipresaAlle = Date.now();\n      isGuidedPaused = false;\n")
    r("""      guidedInterval = setInterval(() => {
        if (isGuidedPaused) return;
        guidedRemaining--;
        updateGuidedUI();
        if (guidedRemaining <= 0) finishGuidedSessionEarly();
      }, 1000);
    }""","""      guidedInterval = setInterval(aggiornaPratica, 250);
    }

    function praticaTrascorsaMs() {
      if (!activeGuided) return 0;
      const inCorso = isGuidedPaused ? 0 : Math.max(0, Date.now() - praticaRipresaAlle);
      return Math.min(activeGuided.durationSec * 1000, praticaGiaFattaMs + inCorso);
    }

    function aggiornaPratica() {
      if (!activeGuided || isGuidedPaused) return;
      guidedRemaining = Math.ceil((activeGuided.durationSec * 1000 - praticaTrascorsaMs()) / 1000);
      updateGuidedUI();
      if (guidedRemaining <= 0) finishGuidedSessionEarly();
    }""")
    fn('updateGuidedUI',"""
    function updateGuidedUI() {
      if (!activeGuided) return;
      const total = activeGuided.durationSec;
      const elapsed = total - guidedRemaining;
      const m = Math.floor(guidedRemaining / 60);
      const s = guidedRemaining % 60;
      document.getElementById('guided-timer-text').textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;

      // Ogni passo ha la sua durata in secondi
      const passi = activeGuided.steps;
      let indice = 0;
      let inizio = 0;
      while (indice < passi.length - 1 && elapsed >= inizio + passi[indice].sec) {
        inizio += passi[indice].sec;
        indice++;
      }
      let testo = passi[indice].testo;
      if (passi[indice].ritmo) {
        const ciclo = passi[indice].ritmo.reduce((somma, f) => somma + f[1], 0);
        let dentro = (elapsed - inizio) % ciclo;
        for (const [azione, durata] of passi[indice].ritmo) {
          if (dentro < durata) { testo = `${azione}… ${durata - dentro}`; break; }
          dentro -= durata;
        }
      }
      document.getElementById('guided-step-indicator').textContent = `Fase ${indice + 1} di ${passi.length}`;
      document.getElementById('guided-voice-prompt').textContent = testo;
      document.getElementById('guided-progress-bar').style.width = `${Math.min(100, (elapsed / total) * 100)}%`;
    }""")
    fn('toggleGuidedPlayback',"""
    function toggleGuidedPlayback() {
      if (isGuidedPaused) {
        praticaRipresaAlle = Date.now();
        isGuidedPaused = false;
      } else {
        praticaGiaFattaMs = praticaTrascorsaMs();
        isGuidedPaused = true;
      }
      document.getElementById('guided-play-pause-btn').textContent = isGuidedPaused ? '▶ Riprendi' : '⏸ Pausa Pratica';
    }""")
    fn('closeGuidedPlayer',"""
    function closeGuidedPlayer() {
      clearInterval(guidedInterval);
      activeGuided = null;
      document.getElementById('guided-player-overlay').classList.add('hidden');
    }""")
    fn('finishGuidedSessionEarly',"""
    // Accredita solo il tempo di pratica fatto
    function finishGuidedSessionEarly() {
      if (!activeGuided) return;
      const titolo = activeGuided.title;
      const fattoMs = praticaTrascorsaMs();
      const fineMs = isGuidedPaused ? Date.now() : Math.min(Date.now(), praticaRipresaAlle + activeGuided.durationSec * 1000 - praticaGiaFattaMs);
      closeGuidedPlayer();
      accreditaAttivita(fattoMs / 1000, titolo, fineMs);
    }""")
    r('✓ Completa (+15m)','✓ Termina qui'); r('>+15m bioma</span>','>Tempo reale</span>')

    # ---------- 3. Lettura, ascolto e Scudo ----------
    r('''            <button onclick="completeReadingExcerpt()" class="w-full py-2.5 rounded-2xl bg-salvia hover:bg-muschio text-crema font-semibold text-xs transition shrink-0">
              ✓ Ho letto con calma (+15m nel Bosco 🌱)''','''            <button id="reading-excerpt-btn" onclick="toggleLettura()" class="w-full py-2.5 rounded-2xl bg-salvia hover:bg-muschio text-crema font-semibold text-xs transition shrink-0">
              ▶ Inizia a leggere''')
    r('''            <button onclick="logPaperBookPages()" class="px-3 py-2 rounded-xl bg-terracotta/15 hover:bg-terracotta text-terracotta hover:text-white font-bold text-xs transition">
              +10 Pagine (+20m) 📖
            </button>''','''            <div class="flex items-center gap-1.5 shrink-0">
              <button onclick="logPaperBookPages()" class="px-3 py-2 rounded-xl bg-terracotta/15 hover:bg-terracotta text-terracotta hover:text-white font-bold text-xs transition">
                +10 pagine
              </button>
              <button onclick="preparaPausaLettura()" class="px-3 py-2 rounded-xl bg-salvia hover:bg-muschio text-crema font-bold text-xs transition">
                ▶ Leggo ora
              </button>
            </div>''')
    r('''              <button onclick="completeAudiobookChapter()" class="px-3 py-2.5 rounded-2xl bg-white/15 hover:bg-white/25 text-crema font-semibold text-xs transition">
                ✓ +20m
              </button>
''',''); r('Natura & Quiete • 6m','Natura & Quiete • estratto'); r('Filosofia • 8m','Filosofia • estratto'); r('▶ Ascolta Capitolo\n','▶ Ascolta estratto\n')
    r('🌱 Torna al Bosco (+15m salvati)','🌱 Torna al Bosco e fai una pausa')
    fn('completeReadingExcerpt',"""
    // Il tempo parte quando inizi a leggere. Gli estratti sono brevi: massimo 5 minuti.
    const LETTURA_MAX_SEC = 300;
    let letturaIniziataAlle = null;
    let letturaInterval = null;

    function letturaSecondi() {
      return letturaIniziataAlle === null ? 0 : Math.min(LETTURA_MAX_SEC, Math.floor((Date.now() - letturaIniziataAlle) / 1000));
    }

    function toggleLettura() {
      if (letturaIniziataAlle !== null) {
        concludiLettura();
        return;
      }
      stopAudiobookSpeech();
      letturaIniziataAlle = Date.now();
      aggiornaPulsanteLettura();
      letturaInterval = setInterval(aggiornaPulsanteLettura, 1000);
    }

    function aggiornaPulsanteLettura() {
      const sec = letturaSecondi();
      document.getElementById('reading-excerpt-btn').textContent = letturaIniziataAlle === null
        ? '▶ Inizia a leggere'
        : `✓ Ho finito di leggere (${Math.floor(sec / 60)}:${String(sec % 60).padStart(2, '0')})`;
    }

    function concludiLettura() {
      if (letturaIniziataAlle === null) return;
      const sec = letturaSecondi();
      const fineMs = letturaIniziataAlle + sec * 1000;
      letturaIniziataAlle = null;
      clearInterval(letturaInterval);
      aggiornaPulsanteLettura();
      accreditaAttivita(sec, '📖 Lettura estratto', fineMs);
    }""")
    r("    function loadBookExcerpt(idx) {\n","    function loadBookExcerpt(idx) {\n      concludiLettura();\n")
    fn('logPaperBookPages',"""
    // Le pagine non valgono minuti: il tempo si conta avviando una pausa di lettura
    function logPaperBookPages() {
      appState.bookPagesRead += 10;
      saveState();
      updateAllUI();
      showToast(`Segnate 10 pagine: ${appState.bookPagesRead} in tutto`, '📖');
    }

    function preparaPausaLettura() {
      switchTab('giardino', document.querySelectorAll('.nav-btn')[0]);
      if (pausaAperta) {
        showToast('Hai già una pausa in corso: buona lettura', '📖');
        return;
      }
      selectSessionTag('Lettura', '📖', document.querySelector('#session-tags-row .tag-btn'));
      showToast('Scegli quanto vuoi leggere, poi avvia la pausa', '📖');
    }""")
    fn('toggleAudiobookSpeech',"""
    // Conta solo il tempo in cui la voce sta davvero leggendo
    let ascoltoIniziatoAlle = null;

    function toggleAudiobookSpeech() {
      if (isAudiobookSpeaking) {
        stopAudiobookSpeech();
        return;
      }
      if (!('speechSynthesis' in window)) {
        showToast('La lettura ad alta voce non è disponibile su questo dispositivo', '🎧');
        return;
      }
      concludiLettura();
      const ab = AUDIOBOOKS[currentAudiobookIdx];
      isAudiobookSpeaking = true;
      document.getElementById('audiobook-play-btn').textContent = '⏹ Ferma ascolto';

      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(ab.text);
      utter.lang = 'it-IT';
      utter.rate = 0.9;
      utter.onstart = () => { if (voceInCorso === utter) ascoltoIniziatoAlle = Date.now(); };
      utter.onend = () => { if (voceInCorso === utter) stopAudiobookSpeech(); };
      utter.onerror = () => {
        if (voceInCorso !== utter) return;
        stopAudiobookSpeech();
        showToast('La voce non è partita. Riprova tra poco', '🎧');
      };
      voceInCorso = utter;
      window.speechSynthesis.speak(utter);
      showToast(`Riproduzione: ${ab.title}`, '🎧');
    }""")
    r("    let ascoltoIniziatoAlle = null;\n","    let ascoltoIniziatoAlle = null;\n    let voceInCorso = null;\n")
    fn('stopAudiobookSpeech',"""
    function stopAudiobookSpeech() {
      const sec = ascoltoIniziatoAlle === null ? 0 : Math.floor((Date.now() - ascoltoIniziatoAlle) / 1000);
      const eraAttivo = isAudiobookSpeaking;
      isAudiobookSpeaking = false;
      ascoltoIniziatoAlle = null;
      voceInCorso = null;
      document.getElementById('audiobook-play-btn').textContent = '▶ Ascolta estratto';
      if (eraAttivo && 'speechSynthesis' in window) window.speechSynthesis.cancel();
      if (sec > 0) accreditaAttivita(sec, `🎧 ${AUDIOBOOKS[currentAudiobookIdx].title}`);
    }""")
    fn('completeAudiobookChapter',"")
    r("        addPauseMinutesToBiome(15, `📖 Scudo: scelto Libro`);\n","        saveState();\n        updateAllUI();\n")
    r("        switchTab('lettura', readingNavBtn);\n","        switchTab('lettura', readingNavBtn);\n        showToast(`Non hai aperto ${activeShieldApp.name}. Il tempo conta da quando inizi a leggere`, '📖');\n")
    r("        addPauseMinutesToBiome(15, `🛡️ Evitato ${activeShieldApp.name}`);\n","        saveState();\n        updateAllUI();\n")
    r("        switchTab('giardino', gardenNavBtn);\n","        switchTab('giardino', gardenNavBtn);\n        showToast(`Non hai aperto ${activeShieldApp.name}. Avvia una pausa per far crescere il bosco`, '🌱');\n")
    for x in ['weeklyData','totalSavedWeek','lastUnlockMeta','completeAudiobookChapter','completeReadingExcerpt']: assert x not in s,x
    return s
