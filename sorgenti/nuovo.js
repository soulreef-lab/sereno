    // =========================================================================
    // 13. DISEGNI E IMMAGINI DA CONDIVIDERE
    // =========================================================================
    function disegnoSpecie(sp, lato) {
      return `<svg viewBox="0 0 64 64" width="${lato}" height="${lato}" class="shrink-0 block" aria-hidden="true">${DISEGNI[sp.id] || ''}</svg>`;
    }

    function immagineDaSvg(contenuto, viewBox, larghezza, altezza) {
      return new Promise((riuscito, fallito) => {
        const img = new Image();
        img.onload = () => riuscito(img);
        img.onerror = fallito;
        img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" width="${larghezza}" height="${altezza}">${contenuto}</svg>`);
      });
    }

    function scaricaCanvas(canvas, nomeFile) {
      const link = document.createElement('a');
      link.download = nomeFile;
      link.href = canvas.toDataURL('image/png');
      document.body.appendChild(link);
      link.click();
      link.remove();
    }

    // Condivide l'immagine con le app del telefono; se non si può, la scarica
    async function condividiCanvas(canvas, nomeFile, testo) {
      const blob = await new Promise(ok => canvas.toBlob(ok, 'image/png'));
      const file = new File([blob], nomeFile, { type: 'image/png' });
      if (navigator.canShare && navigator.canShare({ files: [file] })) {
        try {
          await navigator.share({ files: [file], text: testo });
          return;
        } catch (e) {
          if (e.name === 'AbortError') return;
        }
      }
      scaricaCanvas(canvas, nomeFile);
      showToast('Immagine scaricata sul telefono', '✅');
    }

    // =========================================================================
    // 14. SPECIE RARE: UNA PIANTA E UN ANIMALE NASCOSTI IN OGNI BIOMA
    // Pianta: costanza. Animale: pause intere di fila, oppure bioma completato in fretta.
    // Le regole non vengono mai mostrate a chi usa l'app.
    // =========================================================================
    const RARE_GIORNI_DI_FILA = [3, 4, 5, 7, 7, 10, 14];
    const RARE_PAUSE_INTERE = [3, 4, 5, 6, 7, 8, 10];
    const RARE_MINUTI_AL_GIORNO = 15;   // un giorno vale se ha almeno 15 minuti
    const RARE_PAUSA_MINIMA = 15;       // una pausa vale se dura almeno 15 minuti
    const RARE_TETTO_GIORNO = 180;      // per la rapidità contano al massimo 3 ore al giorno
    let sorpreseInCoda = [];
    let sorpresaAperta = null;

    function giornoSuccessivo(chiave, passi = 1) {
      const [a, m, g] = chiave.split('-').map(Number);
      return chiaveGiorno(new Date(a, m - 1, g + passi));
    }

    function serieMigliore(giorni) {
      let migliore = 0;
      Object.keys(giorni).filter(k => giorni[k] >= RARE_MINUTI_AL_GIORNO).forEach(k => {
        if (giorni[giornoSuccessivo(k, -1)] >= RARE_MINUTI_AL_GIORNO) return;
        let n = 1;
        while (giorni[giornoSuccessivo(k, n)] >= RARE_MINUTI_AL_GIORNO) n++;
        migliore = Math.max(migliore, n);
      });
      return migliore;
    }

    function biomaVeloce(biome) {
      const giorni = Object.keys(appState.giorniBioma).sort();
      if (giorni.length === 0 || appState.biomeMinutesAccumulated < biome.targetMinutes) return false;
      const limite = giornoSuccessivo(giorni[0], Math.ceil(biome.targetMinutes / 120));
      const validi = giorni.filter(g => g < limite).reduce((s, g) => s + Math.min(RARE_TETTO_GIORNO, appState.giorniBioma[g]), 0);
      return validi >= biome.targetMinutes;
    }

    function controllaRare(fineMs) {
      const i = appState.currentBiomeIndex;
      const biome = BIOMES_PROGRESSION[i];
      const [pianta, animale] = biome.rare;
      const trovate = [];
      if (!appState.sorprese[pianta.id] && serieMigliore(appState.giorniBioma) >= RARE_GIORNI_DI_FILA[i]) trovate.push(pianta);
      if (!appState.sorprese[animale.id] && (appState.pauseDiFila >= RARE_PAUSE_INTERE[i] || biomaVeloce(biome))) trovate.push(animale);
      if (trovate.length === 0) return;
      const quando = new Date(fineMs).toLocaleDateString('it-IT', { day: 'numeric', month: 'long', year: 'numeric' });
      trovate.forEach(sp => {
        appState.sorprese[sp.id] = { quando };
        sorpreseInCoda.push({ sp, biome });
      });
      saveState();
      renderGardenAndFauna();
      updateAllUI();
      setTimeout(mostraProssimaSorpresa, 900);
    }

    function mostraProssimaSorpresa() {
      if (sorpresaAperta || sorpreseInCoda.length === 0) return;
      sorpresaAperta = sorpreseInCoda.shift();
      const { sp, biome } = sorpresaAperta;
      document.getElementById('sorpresa-disegno').innerHTML = disegnoSpecie(sp, 190);
      document.getElementById('sorpresa-nome').textContent = sp.name;
      document.getElementById('sorpresa-sci').textContent = sp.sci;
      document.getElementById('sorpresa-bio').textContent = sp.bio;
      document.getElementById('sorpresa-dove').textContent = `${sp.kind === 'flora' ? 'Pianta rara' : 'Animale raro'} • ${biome.name}`;
      document.getElementById('sorpresa-modal').classList.remove('hidden');
      playChimeFeedback(659);
    }

    function chiudiSorpresa() {
      document.getElementById('sorpresa-modal').classList.add('hidden');
      sorpresaAperta = null;
      mostraProssimaSorpresa();
    }

    async function condividiSorpresa() {
      if (!sorpresaAperta) return;
      const { sp, biome } = sorpresaAperta;
      const canvas = document.createElement('canvas');
      canvas.width = 1080;
      canvas.height = 1080;
      const ctx = canvas.getContext('2d');
      const cielo = ctx.createLinearGradient(0, 0, 0, 1080);
      cielo.addColorStop(0, biome.skyColors[0]);
      cielo.addColorStop(1, biome.skyColors[1]);
      ctx.fillStyle = cielo;
      ctx.fillRect(0, 0, 1080, 1080);
      ctx.fillStyle = biome.hills[1];
      ctx.beginPath(); ctx.moveTo(0, 690); ctx.quadraticCurveTo(540, 600, 1080, 690); ctx.lineTo(1080, 1080); ctx.lineTo(0, 1080); ctx.fill();
      ctx.drawImage(await immagineDaSvg(DISEGNI[sp.id], '0 0 64 64', 600, 600), 240, 110, 600, 600);
      ctx.fillStyle = '#2C4233';
      ctx.beginPath(); ctx.roundRect(60, 770, 960, 250, 48); ctx.fill();
      ctx.textAlign = 'center';
      ctx.fillStyle = '#F7F5F0';
      let corpo = 68;
      do { ctx.font = `600 ${corpo}px Fraunces, serif`; corpo -= 4; } while (ctx.measureText(sp.name).width > 880);
      ctx.fillText(sp.name, 540, 862);
      ctx.font = '500 34px "Plus Jakarta Sans", sans-serif';
      ctx.fillStyle = '#E2A482';
      ctx.fillText(`${sp.kind === 'flora' ? 'Pianta rara' : 'Animale raro'} • ${biome.name}`, 540, 918);
      ctx.fillStyle = 'rgba(247,245,240,.8)';
      ctx.fillText('Trovato lontano dal telefono, con Sereno'.replace('Trovato', sp.kind === 'flora' ? 'Trovata' : 'Trovato'), 540, 972);
      condividiCanvas(canvas, `sereno-${sp.id}.png`, `Guarda chi è comparso nel mio bosco: ${sp.name}. Non so ancora come ho fatto 🌿`);
    }

    // =========================================================================
    // 15. ESOPIANETI (VISIBILI E SFOCATI, SI APRIRANNO CON PLUS)
    // I pianeti sono veri, la vita è immaginata.
    // =========================================================================
    const ESOPIANETI = [
      { nome: 'Proxima Centauri b', anni: '4,2', anno: 11, cielo: ['#3B1220', '#C4553F'], stella: '#FF9A6B', suolo: ['#5A2138', '#34122A'], luce: '#63F5D2' },
      { nome: 'Teegarden b', anni: '12,5', anno: 5, cielo: ['#2A1038', '#B04A6E'], stella: '#FF7A5C', suolo: ['#4A2A6A', '#241244'], luce: '#FFE06B' },
      { nome: 'TRAPPIST-1 e', anni: '40', anno: 6, cielo: ['#10243F', '#E07A4A'], stella: '#FFB37A', suolo: ['#1F4A5C', '#0E2A3A'], luce: '#9BF56E' },
      { nome: 'LHS 1140 b', anni: '49', anno: 25, cielo: ['#06304A', '#4FA8B8'], stella: '#FFC48F', suolo: ['#0F5B73', '#063850'], luce: '#FF8AD0' },
      { nome: 'TOI-700 d', anni: '101', anno: 37, cielo: ['#2B1E4F', '#E79A6A'], stella: '#FFD29A', suolo: ['#5C3A66', '#321E46'], luce: '#7AD7FF' },
      { nome: 'Kepler-442 b', anni: '1.200', anno: 112, cielo: ['#1B3B5F', '#F2C27A'], stella: '#FFE3A8', suolo: ['#3E6B55', '#1E4038'], luce: '#FFB347' }
    ];

    function scenaPianeta(p, i) {
      const piante = [24, 52, 84, 118, 142].map((x, k) => {
        const h = 22 + ((i * 7 + k * 13) % 20);
        return `<path d="M${x} 96Q${x + (k % 2 ? 7 : -7)} ${96 - h / 2} ${x} ${96 - h}" stroke="${p.luce}" stroke-width="2.4" fill="none" opacity=".75"/><circle cx="${x}" cy="${96 - h}" r="${5 + (k + i) % 3 * 2}" fill="${p.luce}"/>`;
      }).join('');
      return `<svg viewBox="0 0 160 100" preserveAspectRatio="xMidYMax slice" class="pianeta-scena" aria-hidden="true">
        <defs><linearGradient id="cp${i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${p.cielo[0]}"/><stop offset="1" stop-color="${p.cielo[1]}"/></linearGradient></defs>
        <rect width="160" height="100" fill="url(#cp${i})"/><circle cx="${40 + i * 15}" cy="34" r="${15 + (i % 3) * 4}" fill="${p.stella}"/><circle cx="${136 - i * 14}" cy="18" r="5" fill="#ffffff66"/>
        <path d="M0 76Q40 58 86 74T160 66V100H0Z" fill="${p.suolo[0]}"/><path d="M0 90Q60 76 160 88V100H0Z" fill="${p.suolo[1]}"/>${piante}</svg>`;
    }

    function mostraMondi(quali) {
      const terra = quali === 'terra';
      document.getElementById('vista-terra').classList.toggle('hidden', !terra);
      document.getElementById('vista-esopianeti').classList.toggle('hidden', terra);
      document.getElementById('vista-esopianeti').classList.toggle('flex', !terra);
      [['mondi-terra-btn', terra], ['mondi-eso-btn', !terra]].forEach(([id, attivo]) => {
        const b = document.getElementById(id);
        b.setAttribute('aria-pressed', attivo);
        b.classList.toggle('bg-white', attivo);
        b.classList.toggle('shadow-sm', attivo);
        b.classList.toggle('text-muschio', attivo);
        b.classList.toggle('text-testoTenue', !attivo);
      });
      if (terra) return;
      document.getElementById('esopianeti-griglia').innerHTML = ESOPIANETI.map((p, i) => `
        <button type="button" onclick="apriPlus()" class="relative rounded-2xl overflow-hidden text-left min-h-0 flex flex-col justify-end" aria-label="${p.nome}, si aprirà con Plus">
          ${scenaPianeta(p, i)}
          <span class="absolute top-2 right-2 text-[12px] font-bold text-white px-2 py-0.5 rounded-full" style="background:#0007">🔒 Plus</span>
          <span class="relative block p-2.5 text-white" style="background:linear-gradient(#0000,#000b)">
            <span class="block font-serif text-[15px] font-bold leading-tight">${p.nome}</span>
            <span class="block text-[12px] leading-snug">${p.anni} anni luce • un anno dura ${p.anno} giorni</span>
          </span>
        </button>`).join('');
    }

    // =========================================================================
    // 16. PLUS E PROFILO
    // =========================================================================
    function apriPlus() { document.getElementById('plus-modal').classList.remove('hidden'); }
    function chiudiPlus() { document.getElementById('plus-modal').classList.add('hidden'); }

    function aggiornaProfilo() {
      document.getElementById('profilo-obiettivo').textContent = appState.goal;
      document.getElementById('profilo-limite').textContent = formatMinutes(appState.dailyLimitMinutes);
    }
    function apriProfilo() {
      aggiornaProfilo();
      chiediCancella(false);
      document.getElementById('profilo-modal').classList.remove('hidden');
    }
    function chiudiProfilo() { document.getElementById('profilo-modal').classList.add('hidden'); }

    function cambiaObiettivo() {
      chiudiProfilo();
      reopenOnboarding();
    }

    function cambiaLimite(delta) {
      appState.dailyLimitMinutes = Math.min(240, Math.max(15, appState.dailyLimitMinutes + delta));
      saveState();
      aggiornaProfilo();
      renderMonitoredApps();
    }

    function esportaDati() {
      const link = document.createElement('a');
      link.download = `sereno-dati-${chiaveGiorno()}.json`;
      link.href = URL.createObjectURL(new Blob([JSON.stringify(appState, null, 2)], { type: 'application/json' }));
      document.body.appendChild(link);
      link.click();
      link.remove();
      showToast('Dati scaricati sul telefono', '✅');
    }

    function esciDalProfilo() {
      chiudiProfilo();
      document.getElementById('apertura').classList.remove('hidden');
    }

    function chiediCancella(chiedi) {
      document.getElementById('cancella-btn').classList.toggle('hidden', chiedi);
      document.getElementById('cancella-conferma').classList.toggle('hidden', !chiedi);
    }

    function cancellaTutto() {
      clearInterval(timerInterval);
      pausaAperta = false;
      isTimerRunning = false;
      try { localStorage.removeItem('sereno_v1_0_da_zero'); } catch (e) {}
      location.reload();
    }

    // =========================================================================
    // 17. INVITI ALLA CERCHIA
    // Da collegare: LINK_INVITO con l'indirizzo sul Play Store. La rubrica non viene mai letta.
    // =========================================================================
    const LINK_INVITO = '';

    function invitaAmico(modo) {
      const testo = `Sto facendo crescere un bosco passando meno tempo sul telefono. Si chiama Sereno: vuoi coltivare il tuo?${LINK_INVITO ? ` ${LINK_INVITO}` : ''}`;
      if (modo === 'whatsapp') {
        window.open(`https://wa.me/?text=${encodeURIComponent(testo)}`, '_blank', 'noopener');
      } else if (navigator.share) {
        navigator.share({ text: testo }).catch(() => {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(testo).then(() => showToast('Invito copiato: incollalo dove vuoi', '✅'), () => showToast('Non riesco a copiare l’invito. Usa WhatsApp', '⚠️'));
      } else {
        showToast('Su questo telefono usa WhatsApp per invitare', '⚠️');
      }
    }

    // =========================================================================
    // 18. MANDALA
    // Sullo schermo vale solo il tempo in cui si colora davvero, massimo 5 minuti al giorno.
    // =========================================================================
    const MANDALA_MAX_SEC = 300;
    const MANDALA_FERMO_SEC = 20;
    const MANDALA_COLORI = ['#2C4233', '#5F8A62', '#A9C48E', '#F2C14E', '#E08A4E', '#C4533F', '#8A5A9E', '#5B8DB8', '#FFFFFF'];
    const MANDALA_NOMI = ['Girasole', 'Neve', 'Onda'];
    let mandalaColore = MANDALA_COLORI[4];
    let mandalaSecondi = 0;
    let mandalaUltimoTocco = null;

    function formaMandala(forma, r0, r1, l) {
      const m = (r0 + r1) / 2;
      if (forma === 'petalo') return `M0 ${-r0}C${l} ${-m + (r1 - r0) * 0.12} ${l} ${-r1 + (r1 - r0) * 0.28} 0 ${-r1}C${-l} ${-r1 + (r1 - r0) * 0.28} ${-l} ${-m + (r1 - r0) * 0.12} 0 ${-r0}Z`;
      if (forma === 'rombo') return `M0 ${-r0}L${l} ${-m}L0 ${-r1}L${-l} ${-m}Z`;
      if (forma === 'goccia') return `M0 ${-r0}C${l * 0.4} ${-m} ${l} ${-m} ${l} ${-r1 + l}A${l} ${l} 0 0 0 ${-l} ${-r1 + l}C${-l} ${-m} ${-l * 0.4} ${-m} 0 ${-r0}Z`;
      if (forma === 'tondo') return `M0 ${-m - l}A${l} ${l} 0 1 1 0 ${-m + l}A${l} ${l} 0 1 1 0 ${-m - l}Z`;
      const a = l * Math.PI / 180; // spicchio: l è metà angolo in gradi
      const p = (r, s) => `${(r * Math.sin(s * a)).toFixed(2)} ${(-r * Math.cos(a)).toFixed(2)}`;
      return `M${p(r0, -1)}L${p(r1, -1)}A${r1} ${r1} 0 0 1 ${p(r1, 1)}L${p(r0, 1)}A${r0} ${r0} 0 0 0 ${p(r0, -1)}Z`;
    }

    // forma, quante volte, raggio interno, raggio esterno, larghezza, rotazione iniziale
    const MANDALA_DISEGNI = [
      [['spicchio', 24, 84, 98, 7.5, 0], ['petalo', 24, 52, 88, 9, 7.5], ['petalo', 12, 34, 76, 14, 0], ['tondo', 12, 74, 82, 4.6, 0], ['petalo', 12, 18, 56, 12, 15], ['goccia', 12, 12, 34, 5, 0], ['tondo', 1, -15, 15, 15, 0]],
      [['spicchio', 12, 78, 98, 15, 15], ['rombo', 12, 60, 96, 12, 0], ['rombo', 12, 44, 84, 11, 15], ['tondo', 6, 68, 80, 6, 0], ['rombo', 6, 20, 72, 14, 0], ['goccia', 6, 18, 60, 9, 30], ['petalo', 12, 10, 34, 6, 0], ['tondo', 1, -11, 11, 11, 0]],
      [['spicchio', 16, 86, 98, 11.25, 0], ['goccia', 16, 50, 92, 14, 11.25], ['tondo', 16, 76, 86, 5, 11.25], ['goccia', 16, 34, 70, 11, 0], ['goccia', 8, 20, 54, 13, 22.5], ['tondo', 8, 38, 46, 5, 22.5], ['petalo', 8, 10, 40, 9, 0], ['tondo', 1, -13, 13, 13, 0]]
    ];

    function parti(indice) {
      const elenco = [];
      MANDALA_DISEGNI[indice].forEach(([forma, n, r0, r1, l, a0], anello) => {
        for (let k = 0; k < n; k++) elenco.push({ id: `${anello}-${k}`, anello, d: formaMandala(forma, r0, r1, l), giro: a0 + k * 360 / n });
      });
      return elenco;
    }

    function svgMandala(indice, colori) {
      return parti(indice).map(p => `<path data-p="${p.id}" d="${p.d}" transform="rotate(${p.giro})" fill="${colori[p.id] || '#FFFFFF'}" stroke="#2C4233" stroke-width=".9" stroke-linejoin="round"/>`).join('');
    }

    function coloriMandala() {
      const m = appState.mandala;
      if (!m.colori[m.indice]) m.colori[m.indice] = {};
      return m.colori[m.indice];
    }

    function mostraMandala() {
      const m = appState.mandala;
      document.getElementById('mandala-svg').innerHTML = svgMandala(m.indice, coloriMandala());
      document.getElementById('mandala-scelta').innerHTML = MANDALA_NOMI.map((nome, i) => `<button type="button" onclick="scegliMandala(${i})" aria-pressed="${i === m.indice}" class="px-2.5 py-1.5 rounded-lg text-sm font-semibold ${i === m.indice ? 'bg-white text-muschio shadow-sm' : 'text-testoTenue'}">${nome}</button>`).join('');
      document.getElementById('mandala-colori').innerHTML = MANDALA_COLORI.map((c, i) => `<button type="button" onclick="scegliColoreMandala(${i})" aria-label="${i === 8 ? 'Gomma' : `Colore ${i + 1}`}" aria-pressed="${c === mandalaColore}" class="aspect-square w-full rounded-full ${c === mandalaColore ? 'colore-scelto' : ''}" style="background:${c};box-shadow:inset 0 0 0 1.5px #2C423333"></button>`).join('');
      document.getElementById('mandala-giro-btn').textContent = m.giroIntero ? 'Coloro: tutto il giro' : 'Coloro: un pezzo';
    }

    function apriMandala() {
      switchTab('mandala');
      mandalaSecondi = 0;
      mandalaUltimoTocco = null;
      mostraMandala();
    }

    function scegliMandala(i) { appState.mandala.indice = i; appState.mandala.passi = []; saveState(); mostraMandala(); }
    function scegliColoreMandala(i) { mandalaColore = MANDALA_COLORI[i]; mostraMandala(); }
    function cambiaGiroMandala() { appState.mandala.giroIntero = !appState.mandala.giroIntero; saveState(); mostraMandala(); }

    function coloraMandala(evento) {
      const pezzo = evento.target.closest('[data-p]');
      if (!pezzo) return;
      const ora = Date.now();
      if (mandalaUltimoTocco !== null) mandalaSecondi += Math.min(MANDALA_FERMO_SEC, (ora - mandalaUltimoTocco) / 1000);
      mandalaUltimoTocco = ora;
      const m = appState.mandala;
      const colori = coloriMandala();
      const anello = pezzo.dataset.p.split('-')[0];
      const toccati = m.giroIntero ? parti(m.indice).filter(p => String(p.anello) === anello).map(p => p.id) : [pezzo.dataset.p];
      m.passi.push(toccati.map(id => [id, colori[id] || null]));
      m.passi = m.passi.slice(-30);
      toccati.forEach(id => { colori[id] = mandalaColore; });
      saveState();
      toccati.forEach(id => document.querySelector(`#mandala-svg [data-p="${id}"]`).setAttribute('fill', mandalaColore));
    }

    function annullaMandala() {
      const passo = appState.mandala.passi.pop();
      if (!passo) return;
      const colori = coloriMandala();
      passo.forEach(([id, prima]) => { if (prima) colori[id] = prima; else delete colori[id]; });
      saveState();
      mostraMandala();
    }

    function concludiMandala() {
      const sec = Math.floor(mandalaSecondi);
      mandalaSecondi = 0;
      mandalaUltimoTocco = null;
      if (sec <= 0) return;
      const m = appState.mandala;
      const oggi = chiaveGiorno();
      if (m.giorno !== oggi) { m.giorno = oggi; m.secOggi = 0; }
      const validi = Math.min(sec, MANDALA_MAX_SEC - m.secOggi);
      m.secOggi += Math.max(0, validi);
      saveState();
      if (validi > 0) accreditaAttivita(validi, 'Mandala');
    }

    // Salva il disegno in bianco e prepara una pausa vera
    async function mandalaSuCarta() {
      const canvas = document.createElement('canvas');
      canvas.width = 1600;
      canvas.height = 1600;
      const ctx = canvas.getContext('2d');
      ctx.fillStyle = '#FFFFFF';
      ctx.fillRect(0, 0, 1600, 1600);
      ctx.drawImage(await immagineDaSvg(svgMandala(appState.mandala.indice, {}), '-104 -104 208 208', 1600, 1600), 0, 0, 1600, 1600);
      scaricaCanvas(canvas, `sereno-mandala-${MANDALA_NOMI[appState.mandala.indice].toLowerCase()}.png`);
      switchTab('giardino');
      if (pausaAperta) {
        showToast('Disegno scaricato. La pausa è già in corso', '🖍️');
        return;
      }
      selectSessionTag('Riposo', '🌿', document.querySelector('#session-tags-row [data-tag="Riposo"]'));
      showToast('Disegno scaricato: stampalo, poi avvia la pausa', '🖍️');
    }

    // =========================================================================
    // 19. SCUDO: LIMITI MODIFICABILI E RIFUGIO SERALE
    // =========================================================================
    let scudoInModifica = false;

    function minutiSocialOggi() { return appState.monitoredApps.reduce((s, a) => s + a.used, 0); }

    function rifugioInCorso(data = new Date()) {
      const r = appState.rifugio;
      if (!r.attivo || r.dalle === r.alle) return false;
      const ora = `${String(data.getHours()).padStart(2, '0')}:${String(data.getMinutes()).padStart(2, '0')}`;
      return r.dalle < r.alle ? ora >= r.dalle && ora < r.alle : ora >= r.dalle || ora < r.alle;
    }

    function mostraRifugio() {
      const r = appState.rifugio;
      const btn = document.getElementById('rifugio-btn');
      btn.textContent = r.attivo ? 'Attivo ✓' : 'Attiva';
      btn.setAttribute('aria-pressed', r.attivo);
      btn.style.background = r.attivo ? '#4A6B53' : 'rgba(255,255,255,.16)';
      document.getElementById('rifugio-testo').textContent = `Dalle ${r.dalle} alle ${r.alle}: un respiro più lungo`;
      document.getElementById('rifugio-orari').classList.toggle('hidden', !scudoInModifica);
      document.getElementById('rifugio-orari').classList.toggle('grid', scudoInModifica);
      if (document.activeElement !== document.getElementById('rifugio-dalle')) document.getElementById('rifugio-dalle').value = r.dalle;
      if (document.activeElement !== document.getElementById('rifugio-alle')) document.getElementById('rifugio-alle').value = r.alle;
    }

    function cambiaRifugio() {
      appState.rifugio.attivo = !appState.rifugio.attivo;
      saveState();
      mostraRifugio();
      applyCircadianAndWeather();
      showToast(appState.rifugio.attivo ? `Rifugio attivo dalle ${appState.rifugio.dalle} alle ${appState.rifugio.alle}` : 'Rifugio serale spento', '🌙');
    }

    function salvaOrariRifugio() {
      const dalle = document.getElementById('rifugio-dalle').value;
      const alle = document.getElementById('rifugio-alle').value;
      if (dalle) appState.rifugio.dalle = dalle;
      if (alle) appState.rifugio.alle = alle;
      saveState();
      mostraRifugio();
      applyCircadianAndWeather();
    }

    function modificaScudo() {
      scudoInModifica = !scudoInModifica;
      renderMonitoredApps();
    }

    function cambiaLimiteApp(id, delta) {
      const app = appState.monitoredApps.find(a => a.id === id);
      app.limit = Math.min(120, Math.max(5, app.limit + delta));
      saveState();
      renderMonitoredApps();
    }

    function cambiaProtezioneApp(id) {
      const app = appState.monitoredApps.find(a => a.id === id);
      app.active = !app.active;
      saveState();
      renderMonitoredApps();
    }

    // =========================================================================
    // 20. PROGRESSI
    // =========================================================================
    function giorniDiFila() {
      let giorno = chiaveGiorno();
      if (!appState.minutiPerGiorno[giorno]) giorno = giornoSuccessivo(giorno, -1);
      let n = 0;
      while (appState.minutiPerGiorno[giorno] > 0) { n++; giorno = giornoSuccessivo(giorno, -1); }
      return n;
    }

    function mostraProgressi() {
      const rare = Object.keys(appState.sorprese).length;
      const specie = BIOMES_PROGRESSION.reduce((s, b, i) => s + getUnlockedSpeciesForBiome(i).length, 0) + rare;
      const fila = giorniDiFila();
      document.getElementById('progressi-obiettivo').textContent = appState.goal.toLowerCase();
      document.getElementById('stat-giorni-fila').textContent = fila;
      document.getElementById('stat-giorni-etichetta').textContent = fila === 1 ? 'giorno di fila' : 'giorni di fila';
      document.getElementById('stat-specie').textContent = specie;
      document.getElementById('stat-specie-etichetta').textContent = specie === 1 ? 'specie trovata' : 'specie trovate';
      document.getElementById('progressi-rare').textContent = rare === 0
        ? 'Si dice che in ogni bioma viva qualcuno che non si fa vedere da tutti.'
        : `${rare === 1 ? 'Hai trovato una specie rara' : `Hai trovato ${rare} specie rare`}. In ogni bioma se ne nascondono due.`;
      const umore = appState.umorePerGiorno[chiaveGiorno()];
      document.querySelectorAll('.umore-btn').forEach(b => {
        b.setAttribute('aria-pressed', b.dataset.umore === umore);
        b.classList.toggle('bg-salvia/20', b.dataset.umore === umore);
      });
    }

