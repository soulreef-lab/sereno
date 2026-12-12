# Sereno v1.3: sorgenti e collaudi

La demo finita è il file "Sereno — v1.3 demo — 2026-12-07 22.30.html". Qui c'è quello che serve per modificarla.

## Il modo più semplice
Parti da `sorgenti/sereno-sorgente-prima-della-compilazione.html`: contiene tutta l'app con le classi Tailwind leggibili. Per la v1.4 Android è il file da portare in React.

## Ricostruire la demo come è stata fatta
`build4.py` parte da `base-v1.0.html` e applica in ordine prima pagina, `patch2`, `patch3`, `patch4`, `patch4b`. Poi compila Tailwind 3 e incorpora i caratteri Fraunces e Plus Jakarta Sans (pacchetti `@fontsource-variable`).
I percorsi nei file sono assoluti (`/home/claude/w`, `/home/claude/d/b_v10.html`, `/home/claude/tw`): vanno adattati.
Ordine: `disegni.py`, `scene.py`, `biomi.py`, `build4.py`.

## Dove si trova cosa
- `biomi.py`: biomi, specie, descrizioni, posizioni nella scena.
- `disegni.py`: i 56 disegni.
- `nuovo.js`: specie rare, esopianeti, Plus, profilo, inviti, mandala, Scudo, progressi.
- `schede.py` e `nuovo.html`: pagine nuove.

## Da collegare
- `accediConGoogle()` e `inviaAccessoEmail()`: accesso vero.
- `LINK_INVITO`: indirizzo sul Play Store.
- I dati stanno in localStorage, chiave `sereno_v1_0_da_zero`.

## Collaudi
Servono Python e Playwright. `test2c.py` (29 controlli), `test3c.py` (21), `test4.py` (41), `layout4.py 360x640 390x844` per i testi tagliati.
