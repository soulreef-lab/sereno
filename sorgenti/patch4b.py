# Rifiniture grafiche dopo aver visto le pagine
def applica(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:100],s.count(a)); s=s.replace(a,b)
    # erbario: disegni grandi quanto la casella
    r('''              <div class="flex items-center justify-between">
                ${disegnoSpecie(sp, 46)}
                <span class="text-[11px] font-bold px-1.5 py-0.5 rounded-full ${sp.kind === 'fauna' ? 'bg-terracotta/15 text-terracotta' : 'bg-salvia/15 text-salvia'}">
                  ${kindLabel} • ✓
                </span>
              </div>
''','''              <div class="flex-1 min-h-0">${disegnoPieno(sp)}</div>
''')
    r('''                <div class="flex items-center justify-between">
                  ${disegnoSpecie(sp, 46)}
                  <span class="text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-gray-200 text-testoTenue">${kindLabel}</span>
                </div>
''','''                <div class="flex-1 min-h-0">${disegnoPieno(sp)}</div>
''')
    r("        const kindLabel = sp.kind === 'fauna' ? 'Fauna' : 'Flora';\n\n",'')
    r('<div id="herbarium-grid" class="flex-1 grid grid-cols-2 gap-2 py-1 min-h-0">','<div id="herbarium-grid" class="flex-1 grid grid-cols-2 grid-rows-3 gap-2 py-1 min-h-0">')
    r('bg-white border-salvia/30 shadow-card flex flex-col justify-between cursor-pointer','bg-white border-salvia/30 shadow-card flex flex-col min-h-0 cursor-pointer')
    r('bg-cremaScuro/40 flex flex-col justify-between relative overflow-hidden">','bg-cremaScuro/40 flex flex-col min-h-0 relative overflow-hidden">')
    # biomi: disegni al posto del vuoto, ottava casella per gli esopianeti
    r('class="p-2 rounded-2xl border cursor-pointer transition ${isCurrent','class="p-2 rounded-2xl border cursor-pointer transition flex flex-col min-h-0 overflow-hidden ${isCurrent')
    r('class="p-2 rounded-2xl border border-transparent bg-cremaScuro/55 opacity-75 cursor-pointer">','class="p-2 rounded-2xl border border-transparent bg-cremaScuro/55 cursor-pointer flex flex-col min-h-0 overflow-hidden">')
    r("""<div class="text-[11px] text-testoTenue truncate mt-0.5">${savedCard ? 'Tocca per rivedere foto' : 'Tocca per aprire Erbario'}</div>""","${filaBioma(b, false)}")
    r('<div class="text-[11px] text-testoTenue truncate mt-0.5">Sbircia specie future</div>','${filaBioma(b, true)}')
    r('mt-1 truncate">Liv. ${b.level} • ${b.name}</div>','mt-1 truncate">${b.name}</div>',2)
    r("      }).join('');\n\n      mostraMondi('terra');","""      }).join('') + `
        <button type="button" onclick="mostraMondi('esopianeti')" class="rounded-2xl bg-muschio text-crema text-left p-2 flex flex-col justify-between min-h-0 overflow-hidden">
          <span class="flex items-center justify-between w-full"><span class="text-base">🪐</span><span class="text-[11px] font-bold bg-white/15 px-1.5 py-0.5 rounded-full">Plus</span></span>
          <span class="font-serif text-[15px] font-bold leading-tight">E oltre la Terra? ›</span>
        </button>`;

      mostraMondi('terra');""")
    r('<div id="biomes-list-grid" class="flex-1 grid grid-cols-2 gap-1.5','<div id="biomes-list-grid" class="flex-1 grid grid-cols-2 grid-rows-4 gap-1.5')
    r("    function immagineDaSvg(","""    function disegnoPieno(sp) {
      return `<svg viewBox="0 0 64 64" class="disegno-pieno" aria-hidden="true">${DISEGNI[sp.id]}</svg>`;
    }

    function filaBioma(b, futura) {
      return `<div class="bioma-fila ${futura ? 'futura' : ''}">${[3, 2, 4, 5].map(k => disegnoPieno(b.species[k])).join('')}</div>`;
    }

    // Quando il riquadro è alto, allarga l'inquadratura: tutte le specie restano visibili
    function inquadraBosco() {
      const svg = document.getElementById('garden-svg');
      const q = svg.getBoundingClientRect();
      if (!q.width || !q.height) return;
      const alta = q.width / q.height < 1.5;
      const h = alta ? 340 * q.height / q.width : 225;
      svg.setAttribute('viewBox', alta ? `12 ${(225 - h).toFixed(1)} 340 ${h.toFixed(1)}` : '0 0 360 225');
      document.getElementById('celestial-group').setAttribute('transform', `translate(0 ${((225 - h) * 0.55).toFixed(1)})`);
      document.getElementById('weather-effects-layer').setAttribute('transform', `translate(0 ${(225 - h).toFixed(1)}) scale(1 ${(h / 225).toFixed(3)})`);
    }

    function immagineDaSvg(""")
    r('              <circle cx="80" cy="145" r="2.2" fill="#FEF08A" class="firefly"/>','              '+''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#FFFDF7"/>' for x,y,q in[(30,-20,1.3),(88,-44,1.6),(150,-14,1.2),(212,-36,1.5),(268,-12,1.3),(330,-50,1.6),(58,-84,1.4),(126,-104,1.3),(190,-78,1.6),(250,-96,1.2),(312,-118,1.5),(96,-140,1.4),(224,-150,1.5)])+'\n              <circle cx="80" cy="145" r="2.2" fill="#FEF08A" class="firefly"/>')
    r("      setAccordionLayoutMode(false); // Stato iniziale","      new ResizeObserver(inquadraBosco).observe(document.getElementById('garden-svg'));\n      setAccordionLayoutMode(false); // Stato iniziale")
    r("`Inizia nuovo habitat da zero: Liv. ${nextBiome.level} ${nextBiome.name} →`","`Inizia ${nextBiome.name} →`"); r("'Inizia nuovo ciclo da zero →'","'Ricomincia dalla Pianura →'")
    # lettura: intestazione che sta anche su schermi stretti
    i=s.index('id="reading-audio-btn"'); j=s.index('</button>',i); s=s[:i]+s[i:j].replace('🌧️ Pioggia','🌧️').replace('id="reading-audio-btn"','id="reading-audio-btn" aria-label="Suono della pioggia"')+s[j:]
    r('<div class="relative w-full h-40 rounded-2xl overflow-hidden border border-cremaScuro">','<div class="relative w-full rounded-2xl overflow-hidden border border-cremaScuro" style="aspect-ratio:15/8">')
    # ---------- nome della versione ----------
    r('<title>Sereno v1.0 — Benessere Digitale & Ecosistema Consapevole</title>','<title>Sereno v1.3</title>'); r('4h 00m di quiete • Sereno v1.0','Sereno'); r('LOGICA APPLICATIVA COMPLETA v1.0','LOGICA APPLICATIVA v1.3         ')
    import re
    s,n=re.subn(r'    // =+\n    // SALVATAGGIO OFFLINE DEMO HTML v1\.0\n    // =+\n','',s); assert n==1
    return s
