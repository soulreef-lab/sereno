import re
def applica(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
    def fn(nome,nuovo,pre=''):
        nonlocal s
        m=re.findall(r"    "+pre+"function "+nome+r"\(.*?\n    \}\n",s,re.S); assert len(m)==1,(nome,len(m)); s=s.replace(m[0],(nuovo.strip('\n')+'\n') if nuovo else '')

    # ---------- 1. Via i minuti regalati ----------
    i=s.index('              <div class="flex items-center gap-1 shrink-0">\n                <button onclick="simulateAddPauseMinutes(15)"'); j=s.index('              </div>\n',i)+len('              </div>\n'); s=s[:i]+s[j:]
    fn('simulateAddPauseMinutes','')

    # ---------- 2. La pausa riprende anche se l'app viene chiusa ----------
    r("      secondiResidui: 0, ","      pausaSalvata: null,    // pausa avviata e non ancora finita\n      scudoAttivo: true,\n      meteoScelta: null,     // null | 'posizione' | 'sunny' | 'rain' | 'snow' | 'fog'\n      secondiResidui: 0, ")
    r("    function aggiornaPausa() {","""    function salvaPausa() {
      appState.pausaSalvata = pausaAperta
        ? { durataSec: timerSeconds, giaFattaMs: pausaGiaFattaMs, ripresaAlle: pausaRipresaAlle, inCorso: isTimerRunning }
        : null;
      saveState();
    }

    // Rimette in piedi la pausa lasciata aperta. Se nel frattempo è finita, la accredita.
    function riprendiPausaSalvata() {
      const p = appState.pausaSalvata;
      if (!p || pausaAperta) return;
      const minuti = Math.round(p.durataSec / 60);
      setQuickTimer(minuti, [...document.querySelectorAll('.dur-btn')].find(b => b.dataset.minuti === String(minuti)) || null);
      pausaGiaFattaMs = p.giaFattaMs;
      pausaRipresaAlle = p.ripresaAlle;
      isTimerRunning = p.inCorso;
      pausaAperta = true;
      remainingSeconds = Math.ceil((timerSeconds * 1000 - pausaTrascorsaMs()) / 1000);
      document.getElementById('active-pause-resume-btn').textContent = isTimerRunning ? '⏸' : '▶';
      if (remainingSeconds <= 0) {
        completeActiveSessionNow();
        return;
      }
      updateTimerDisplays();
      setAccordionLayoutMode(true);
      clearInterval(timerInterval);
      timerInterval = setInterval(aggiornaPausa, 1000);
      showToast(isTimerRunning ? 'Bentornato: la pausa è andata avanti' : 'Bentornato: la pausa è ancora sospesa', '🌿');
    }

    function aggiornaPausa() {""")
    s=re.sub(r'onclick="setQuickTimer\((\d+), this\)"',r'data-minuti="\1" onclick="setQuickTimer(\1, this)"',s)
    r("      timerInterval = setInterval(aggiornaPausa, 1000);\n    }\n\n    function togglePauseResumeActive","      timerInterval = setInterval(aggiornaPausa, 1000);\n      salvaPausa();\n    }\n\n    function togglePauseResumeActive")
    r("      document.getElementById('active-pause-resume-btn').textContent = isTimerRunning ? '⏸' : '▶';\n    }\n","      document.getElementById('active-pause-resume-btn').textContent = isTimerRunning ? '⏸' : '▶';\n      salvaPausa();\n    }\n")
    r("      pausaAperta = false;\n      setAccordionLayoutMode(false); // Torna al Selettore espanso\n","      pausaAperta = false;\n      salvaPausa();\n      setAccordionLayoutMode(false); // Torna al Selettore espanso\n")
    r("      pausaAperta = false;\n      remainingSeconds = timerSeconds;","      pausaAperta = false;\n      salvaPausa();\n      remainingSeconds = timerSeconds;")
    r("      showToast(messaggio, '🔑');\n","      showToast(messaggio, '🔑');\n      riprendiPausaSalvata();\n")
    r("      document.getElementById('active-session-tag-pill').textContent = `${emoji} ${label}`;\n    }","      document.getElementById('active-session-tag-pill').textContent = `${emoji} ${label}`;\n      saveState();\n    }")
    for t in ['Lettura','Studio','Riposo','Natura']: r(f'<button onclick="selectSessionTag(\'{t}\'',f'<button data-tag="{t}" onclick="selectSessionTag(\'{t}\'')

    # ---------- 3. Interruttore dello Scudo ----------
    r('<h3 class="font-semibold text-xs text-muschio">Protezione Pausa di 5s</h3>\n            <p class="text-[10px] text-testoTenue">Chiede un respiro intenzionale</p>','<h3 class="font-semibold text-xs text-muschio">Pausa di 5 secondi</h3>\n            <p id="shield-status-text" class="text-[10px] text-testoTenue">Attiva: un respiro prima di aprire l’app</p>')
    r('<input id="shield-master-toggle" type="checkbox" checked','<input id="shield-master-toggle" type="checkbox" aria-label="Pausa di 5 secondi prima di aprire le app" checked')
    r('class="relative inline-flex items-center cursor-pointer">\n            <input id="shield-master-toggle"','class="relative inline-flex items-center cursor-pointer p-2 -m-2">\n            <input id="shield-master-toggle"')
    r("after:top-[2px] after:left-[2px]","after:top-[10px] after:left-[10px]")
    fn('toggleShieldMaster',"""
    function toggleShieldMaster(checkbox) {
      appState.scudoAttivo = checkbox.checked;
      saveState();
      mostraStatoScudo();
      showToast(appState.scudoAttivo ? 'Scudo attivo: un respiro prima di aprire le app' : 'Scudo spento: le app si aprono senza pausa', '🛡️');
    }

    function mostraStatoScudo() {
      document.getElementById('shield-master-toggle').checked = appState.scudoAttivo;
      document.getElementById('shield-status-text').textContent = appState.scudoAttivo
        ? 'Attiva: un respiro prima di aprire l’app'
        : 'Spenta: le app si aprono subito';
      document.querySelectorAll('#monitored-apps-list .app-barra').forEach(el => el.classList.toggle('opacity-40', !appState.scudoAttivo));
    }""")
    r('<div class="flex items-center gap-2.5 flex-1 min-w-0">\n            <span class="text-base">${app.icon}</span>','<div class="app-barra flex items-center gap-2.5 flex-1 min-w-0 transition-opacity">\n            <span class="text-base">${app.icon}</span>')
    r("        listEl.appendChild(row);\n      });\n","        listEl.appendChild(row);\n      });\n      mostraStatoScudo();\n")
    r("      if (!target) return;\n\n      activeShieldApp = target;","      if (!target) return;\n      if (!appState.scudoAttivo) {\n        showToast(`Scudo spento: ${target.name} si aprirebbe subito`, target.icon);\n        return;\n      }\n\n      activeShieldApp = target;")

    # ---------- 4. Meteo: la posizione si chiede dopo, spiegando perché ----------
    r('onclick="cycleWeatherManual()" title="Tocca per testare Sereno, Pioggia, Neve, Nebbia"','onclick="apriMeteo()" title="Scegli il meteo del bosco"')
    r("document.getElementById('weather-pill-btn').textContent = weatherLabels[currentWeatherType];","document.getElementById('weather-pill-btn').textContent = appState.meteoScelta ? weatherLabels[currentWeatherType] : '⛅ Meteo';")
    r("      fetchRealLocalWeather();\n","      ripristinaMeteo();\n")
    i=s.index("    async function fetchRealLocalWeather() {"); j=s.index("    function setWeatherType(",i)
    s=s[:i]+"""    // All'avvio la posizione non viene mai chiesta: si usa solo se è già stata concessa
    async function ripristinaMeteo() {
      if (!appState.meteoScelta) return;
      if (appState.meteoScelta !== 'posizione') {
        setWeatherType(appState.meteoScelta, false);
        return;
      }
      try {
        const permesso = await navigator.permissions.query({ name: 'geolocation' });
        if (permesso.state === 'granted') {
          meteoDallaPosizione(() => {}, () => {});
          return;
        }
      } catch (e) {}
      appState.meteoScelta = null;
      applyCircadianAndWeather();
    }

    function apriMeteo() {
      document.getElementById('meteo-esito').textContent = '';
      document.getElementById('meteo-posizione-btn').disabled = false;
      document.getElementById('meteo-posizione-btn').textContent = 'Usa il meteo di dove sono';
      document.querySelectorAll('.meteo-btn').forEach(b => {
        const scelto = b.dataset.meteo === appState.meteoScelta;
        b.setAttribute('aria-pressed', scelto);
        b.classList.toggle('border-salvia', scelto);
        b.classList.toggle('bg-salvia/10', scelto);
        b.classList.toggle('border-cremaScuro', !scelto);
      });
      document.getElementById('meteo-modal').classList.remove('hidden');
    }

    function chiudiMeteo() {
      document.getElementById('meteo-modal').classList.add('hidden');
    }

    function scegliMeteo(tipo) {
      appState.meteoScelta = tipo;
      saveState();
      chiudiMeteo();
      setWeatherType(tipo, true);
    }

    function usaPosizionePerMeteo() {
      const btn = document.getElementById('meteo-posizione-btn');
      const esito = document.getElementById('meteo-esito');
      btn.disabled = true;
      btn.textContent = 'Cerco il meteo…';
      esito.textContent = '';
      meteoDallaPosizione(
        () => {
          appState.meteoScelta = 'posizione';
          saveState();
          chiudiMeteo();
          applyCircadianAndWeather();
          showToast('Il bosco segue il meteo di dove sei', '⛅');
        },
        motivo => {
          btn.disabled = false;
          btn.textContent = 'Usa il meteo di dove sono';
          esito.textContent = motivo;
        }
      );
    }

    // Coordinate arrotondate a un decimale (circa 10 km), usate solo per questa richiesta
    function meteoDallaPosizione(riuscito, fallito) {
      if (!('geolocation' in navigator)) {
        fallito('Questo dispositivo non fornisce la posizione. Scegli tu il meteo qui sotto.');
        return;
      }
      navigator.geolocation.getCurrentPosition(
        async pos => {
          const lat = pos.coords.latitude.toFixed(1);
          const lon = pos.coords.longitude.toFixed(1);
          try {
            const res = await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current_weather=true`);
            const data = await res.json();
            const code = data.current_weather.weathercode;
            let tipo = 'sunny';
            if ((code >= 71 && code <= 77) || code === 85 || code === 86) tipo = 'snow';
            else if ((code >= 51 && code <= 67) || (code >= 80 && code <= 82) || code >= 95) tipo = 'rain';
            else if (code === 45 || code === 48) tipo = 'fog';
            setWeatherType(tipo, false);
            riuscito();
          } catch (e) {
            fallito('Il servizio meteo non risponde. Riprova tra poco o scegli tu il meteo.');
          }
        },
        errore => fallito(errore.code === 1
          ? 'Posizione non concessa. Puoi attivarla nelle impostazioni del telefono, oppure scegliere tu il meteo.'
          : 'Posizione non trovata. Riprova o scegli tu il meteo.'),
        { timeout: 10000, maximumAge: 1800000 }
      );
    }

"""+s[j:]
    fn('cycleWeatherManual','')
    i=s.index('    <!-- =================================================================== -->\n    <!-- OVERLAY CARTOLINA FOTOGRAFICA')
    pulsanti=''.join(f'''
          <button type="button" data-meteo="{t}" onclick="scegliMeteo('{t}')" class="meteo-btn py-2.5 rounded-xl border-2 border-cremaScuro bg-white text-sm font-semibold text-muschio">{e} {n}</button>''' for t,e,n in [('sunny','☀️','Sereno'),('rain','🌧️','Pioggia'),('snow','❄️','Neve'),('fog','🌫️','Nebbia')])
    s=s[:i]+f'''    <!-- =================================================================== -->
    <!-- METEO DEL BOSCO: POSIZIONE SPIEGATA O SCELTA A MANO                 -->
    <!-- =================================================================== -->
    <div id="meteo-modal" role="dialog" aria-modal="true" aria-labelledby="meteo-titolo" onclick="if (event.target === this) chiudiMeteo()" class="hidden absolute inset-0 z-50 bg-muschio/60 backdrop-blur-sm flex items-end sm:items-center justify-center p-4">
      <div class="bg-crema w-full rounded-3xl p-5 shadow-2xl">
        <div class="flex items-start justify-between gap-3">
          <h2 id="meteo-titolo" class="font-serif text-xl font-bold text-muschio leading-tight">Che tempo fa nel bosco?</h2>
          <button type="button" onclick="chiudiMeteo()" aria-label="Chiudi" class="w-10 h-10 -mt-1.5 -mr-1.5 rounded-full bg-cremaScuro text-muschio font-bold text-sm shrink-0">✕</button>
        </div>
        <p class="text-sm text-testoTenue leading-relaxed mt-2">Se vuoi, il bosco può avere lo stesso tempo che c’è fuori. Serve la tua posizione: viene arrotondata a circa 10 km, inviata al servizio meteo Open-Meteo e non salvata.</p>
        <button type="button" id="meteo-posizione-btn" onclick="usaPosizionePerMeteo()" class="w-full mt-4 py-3 rounded-2xl bg-salvia hover:bg-muschio disabled:opacity-60 text-crema font-semibold text-sm transition">Usa il meteo di dove sono</button>
        <p id="meteo-esito" role="alert" class="text-sm leading-snug mt-2 empty:hidden" style="color:#98401F"></p>
        <p class="text-sm font-semibold text-muschio mt-4 mb-2">Oppure scegli tu</p>
        <div class="grid grid-cols-2 gap-2">{pulsanti}
        </div>
      </div>
    </div>

'''+s[i:]

    # all'avvio: attività scelta l'ultima volta
    r("      setAccordionLayoutMode(false); // Stato iniziale: Selettore espanso, Bosco panoramico\n","      setAccordionLayoutMode(false); // Stato iniziale: Selettore espanso, Bosco panoramico\n      const tagSalvato = document.querySelector(`#session-tags-row [data-tag=\"${appState.activeTag.label}\"]`);\n      if (tagSalvato) selectSessionTag(appState.activeTag.label, appState.activeTag.emoji, tagSalvato);\n")

    # ---------- 5. Testi leggibili ----------
    r('<span id="header-biome-badge">','<span id="header-biome-badge" class="truncate min-w-0">'); r('<span class="text-salvia">▾</span>','<span class="text-salvia shrink-0">▾</span>')
    r('hover:bg-salvia/10 transition truncate">\n          <span id="header-biome-badge"','hover:bg-salvia/10 transition min-w-0">\n          <span id="header-biome-badge"')
    r('<span>Salva v1.0</span>','<span>Salva</span>')
    r('Accumula pause per far nascere la 1ª specie','Qui nascerà la prima specie',2)
    r("""                <div class="flex items-center gap-1.5">
                  <span class="text-[10px] font-bold text-salvia uppercase tracking-wider">Pausa in corso</span>
                  <span id="active-session-tag-pill" class="text-[9px] font-bold bg-crema px-1.5 py-0.5 rounded text-muschio">📖 Lettura</span>
                </div>
                <p class="text-[10px] text-testoTenue truncate mt-0.5">Il tuo ecosistema sta crescendo in silenzio...</p>""","""                <p class="text-sm font-bold text-salvia whitespace-nowrap leading-tight">Pausa in corso</p>
                <span id="active-session-tag-pill" class="text-[11px] font-semibold text-muschio whitespace-nowrap">📖 Lettura</span>""")
    r('px-2.5 py-1 rounded-full">Tempo reale</span>','px-2.5 py-1 rounded-full whitespace-nowrap shrink-0 ml-2">Tempo reale</span>')
    r('<span class="text-xs font-bold bg-salvia/15 text-salvia px-2.5 py-1 rounded-full">\n            <span id="shield-interceptions-count">','<span class="text-xs font-bold bg-salvia/15 text-salvia px-2.5 py-1 rounded-full whitespace-nowrap shrink-0 ml-2">\n            <span id="shield-interceptions-count">')
    r('<span id="herbarium-unlocked-badge" class="','<span id="herbarium-unlocked-badge" class="whitespace-nowrap shrink-0 ml-2 ')
    r('<p class="text-[10px] text-testoTenue">Invece dei social: libri e audiolibri.</p>\n          </div>\n          <div class="flex items-center gap-1.5">','<p class="text-[10px] text-testoTenue">Libri e audiolibri</p>\n          </div>\n          <div class="flex items-center gap-1.5 shrink-0 ml-2">')
    r('leading-snug line-clamp-2" id="audiobook-subtitle-text"','leading-snug mb-3" id="audiobook-subtitle-text"')
    r('`Scoperta ${activeBiome.name}: ${pct}%`','`Bioma scoperto: ${pct}%`'); r('Scoperta bioma: 0%','Bioma scoperto: 0%')
    mappa={'8':'11','9':'11','10':'12','11':'13'}
    s=re.sub(r'text-\[(8|9|10|11)px\]',lambda m:f"text-[{mappa[m.group(1)]}px]",s)
    r("          boxShadow: {","          fontSize: { xs: ['13px', '18px'] },\n          boxShadow: {")
    return s
