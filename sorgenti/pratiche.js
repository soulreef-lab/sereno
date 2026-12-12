    // Durate reali in secondi: la somma dei passi è uguale a durationSec
    const GUIDED_PRACTICES = {
      anchor: {
        category: 'Meditazione',
        title: 'Ancoraggio al Respiro',
        subtitle: 'Centratura rapida',
        durationSec: 180,
        steps: [
          { sec: 25, testo: 'Siediti comodo. Appoggia i piedi a terra e lascia cadere le spalle.' },
          { sec: 25, testo: 'Socchiudi gli occhi. Senti dove il corpo tocca la sedia.' },
          { sec: 40, ritmo: [['Inspira dal naso', 4], ['Espira dalla bocca', 6]] },
          { sec: 30, testo: 'Lascia che il respiro vada da solo. Seguilo mentre entra ed esce.' },
          { sec: 30, testo: 'Se arriva un pensiero, notalo e torna al respiro. Va bene così.' },
          { sec: 30, testo: 'Riapri gli occhi con calma. Decidi tu cosa fare adesso.' }
        ]
      },
      forest_grounding: {
        category: 'Meditazione',
        title: 'Radicamento nel Bosco',
        subtitle: 'Visualizzazione immersiva',
        durationSec: 300,
        steps: [
          { sec: 30, testo: 'Chiudi gli occhi. Fai tre respiri lenti, senza sforzo.' },
          { sec: 35, testo: 'Immagina un sentiero soffice di muschio e foglie.' },
          { sec: 35, testo: 'Cammina piano. Senti il terreno cedere un poco a ogni passo.' },
          { sec: 35, testo: 'Ascolta il fruscio delle fronde mosse dal vento.' },
          { sec: 35, testo: 'Guarda la luce che passa tra i rami e cambia forma.' },
          { sec: 35, testo: 'Appoggia la mano su un tronco. È ruvido, fermo, fresco.' },
          { sec: 35, testo: 'Ogni pensiero superfluo si posa a terra come una foglia.' },
          { sec: 30, testo: 'Senti i piedi ben piantati, come radici.' },
          { sec: 30, testo: 'Torna alla stanza. Muovi le dita e riapri gli occhi.' }
        ]
      },
      body_scan: {
        category: 'Rilassamento',
        title: 'Body Scan & Rilascio Occhi',
        subtitle: 'Scarico tensione digitale',
        durationSec: 240,
        steps: [
          { sec: 25, testo: 'Guarda un punto lontano, fuori dallo schermo.' },
          { sec: 30, testo: 'Chiudi gli occhi. Rilassa i muscoli intorno e distendi la fronte.' },
          { sec: 30, testo: 'Sciogli la mandibola. La lingua riposa morbida.' },
          { sec: 35, testo: 'Abbassa le spalle, lontano dalle orecchie. Libera il collo.' },
          { sec: 30, testo: 'Senti le braccia pesanti. Apri le mani.' },
          { sec: 30, testo: 'Porta l’attenzione alla pancia. Si alza e si abbassa.' },
          { sec: 30, testo: 'Lascia andare gambe e piedi, uno alla volta.' },
          { sec: 30, testo: 'Senti tutto il corpo insieme. Poi riapri gli occhi.' }
        ]
      },
      evening_release: {
        category: 'Rilassamento',
        title: 'Distensione 4-7-8',
        subtitle: 'Un respiro lento prima di dormire',
        durationSec: 300,
        steps: [
          { sec: 30, testo: 'Abbassa le luci. Sdraiati o siediti con la schiena appoggiata.' },
          { sec: 34, testo: 'Faremo quattro respiri lenti. Se ti gira la testa, torna a respirare normalmente.' },
          { sec: 76, ritmo: [['Inspira dal naso', 4], ['Trattieni piano', 7], ['Espira dalla bocca', 8]] },
          { sec: 40, testo: 'Ora respira come viene. Non devi più contare.' },
          { sec: 40, testo: 'Lascia che viso, spalle e mani diventino pesanti.' },
          { sec: 40, testo: 'La giornata è finita. Quello che resta può aspettare domani.' },
          { sec: 40, testo: 'Posa il telefono lontano dal letto. Buonanotte.' }
        ]
      },
      quick_reset: {
        category: 'Reset Rapido',
        title: 'Reset Silenzioso',
        subtitle: 'Pausa anti-sovraccarico',
        durationSec: 60,
        steps: [
          { sec: 15, testo: 'Allontana lo sguardo dallo schermo.' },
          { sec: 30, ritmo: [['Inspira', 4], ['Espira piano', 6]] },
          { sec: 15, testo: 'Non devi rispondere a tutto adesso.' }
        ]
      }
    };
