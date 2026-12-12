import json
# id, tipo(flora|fauna), stadio, nome, nome scientifico, minuti, x, y, dimensione, vola, descrizione
B=[
('pianura','🌱','Pianura Fertile','Pianura Padana',240,'Prati, fossi e grandi querce',['#6BB5E8','#E3F4FC'],['#B6D1B0','#8BB285','#5D875E'],'0.75','p',[
 ('flora','Muschio','Muschio dei prati','Rhytidiadelphus squarrosus',15,50,207,.5,0,'Cresce tra i fili d’erba e trattiene l’umidità come una piccola spugna.'),
 ('flora','Erba','Tarassaco','Taraxacum officinale',45,96,206,.5,0,'Ogni capolino è fatto di tanti fiori minuscoli, preziosi per le prime api dell’anno.'),
 ('flora','Fiore','Papavero','Papaver rhoeas',105,142,205,.55,0,'I petali durano poco, ma una pianta lascia migliaia di semi che aspettano nel terreno.'),
 ('flora','Albero','Farnia','Quercus robur',165,268,200,1.35,0,'La grande quercia delle pianure europee. Può vivere diversi secoli.'),
 ('fauna','Farfalla','Macaone','Papilio machaon',205,112,132,.42,1,'Vola nei prati fioriti. Il suo bruco mangia finocchio selvatico e carota.'),
 ('fauna','Mammifero','Riccio europeo','Erinaceus europaeus',240,222,212,.44,0,'Esce al tramonto in cerca di insetti e lombrichi. D’inverno va in letargo.'),
 ('flora','Rara','Ofride fior d’ape','Ophrys apifera',0,186,208,.6,0,'Un’orchidea spontanea con un petalo che somiglia a un’ape.'),
 ('fauna','Raro','Martin pescatore','Alcedo atthis',0,322,206,.55,0,'Un lampo azzurro lungo i corsi d’acqua. Si tuffa a capofitto per pescare.')]),
('conifere','🌲','Bosco di Conifere','Foreste di abete rosso delle Alpi',480,'Ombra fresca e profumo di resina',['#5FA8D3','#CAE9FF'],['#9AB8AD','#6F9487','#466B5E'],'0.85','c',[
 ('flora','Muschio','Muschio splendente','Hylocomium splendens',30,40,207,.55,0,'Ogni anno aggiunge un piccolo gradino: contandoli si capisce quanti anni ha.'),
 ('flora','Felce','Felce lonchite','Blechnum spicant',110,80,206,.6,0,'Vive sui terreni acidi, sotto gli abeti. Le sue foglie sembrano pettini.'),
 ('flora','Arbusto','Mirtillo nero','Vaccinium myrtillus',210,150,205,.6,0,'Riempie il sottobosco delle abetaie. Le bacche maturano in piena estate.'),
 ('flora','Albero','Abete rosso','Picea abies',320,272,202,1.5,0,'L’albero più diffuso nelle foreste di montagna delle Alpi.'),
 ('fauna','Mammifero','Scoiattolo rosso','Sciurus vulgaris',400,222,211,.45,0,'Nasconde semi e pigne per l’inverno. Quelli dimenticati diventano nuovi alberi.'),
 ('fauna','Rapace notturno','Civetta capogrosso','Aegolius funereus',480,318,176,.45,0,'Nidifica nei vecchi buchi scavati dal picchio nero.'),
 ('flora','Rara','Scarpetta di Venere','Cypripedium calceolus',0,188,208,.6,0,'Ha il fiore più grande tra le orchidee spontanee d’Europa. È protetta: si guarda e non si coglie.'),
 ('fauna','Raro','Lince eurasiatica','Lynx lynx',0,119,204,.6,0,'Il felino più grande d’Europa. Nelle Alpi è tornata, ma vederla è un’occasione rara.')]),
('brughiera','🌾','Brughiera Ventosa','Highlands, Scozia',840,'Colline viola battute dal vento',['#7FB3D5','#D4E6F1'],['#A9B8A6','#879B84','#657A63'],'0.6','b',[
 ('flora','Lichene','Lichene delle brughiere','Cladonia portentosa',60,50,207,.55,0,'Un fungo e un’alga che vivono insieme. Cresce pochi millimetri all’anno.'),
 ('flora','Fiore','Erica cenerina','Erica cinerea',200,100,206,.6,0,'Colora di viola le brughiere asciutte in piena estate.'),
 ('flora','Arbusto','Ginestrone','Ulex europaeus',380,152,205,.7,0,'Al posto delle foglie ha spine. I fiori gialli profumano di cocco.'),
 ('flora','Albero','Betulla pubescente','Betula pubescens',560,272,201,1.35,0,'Uno dei pochi alberi a suo agio tra vento, freddo e terreni poveri.'),
 ('fauna','Mammifero','Lepre variabile','Lepus timidus',700,222,212,.48,0,'D’estate è grigio-bruna, d’inverno diventa quasi tutta bianca.'),
 ('fauna','Rapace','Albanella reale','Circus cyaneus',840,120,122,.6,1,'Vola bassa sopra l’erica. Il maschio passa la preda alla femmina in volo.'),
 ('flora','Rara','Drosera','Drosera rotundifolia',0,188,209,.5,0,'Cresce nella torba umida e cattura insetti con le sue gocce appiccicose.'),
 ('fauna','Raro','Gufo di palude','Asio flammeus',0,320,206,.55,0,'A differenza di molti gufi, caccia spesso anche di giorno.')]),
('valle_alpina','🏔️','Valle Alpina','Alpi, sopra i 1.800 metri',1200,'Pascoli alti e vette silenziose',['#5499C7','#D6EAF8'],['#A3BCC9','#7A99A8','#527382'],'0.9','v',[
 ('flora','Cuscinetto','Silene a cuscinetto','Silene acaulis',90,52,208,.6,0,'Si stringe in un cuscino compatto per ripararsi dal gelo e dal vento.'),
 ('flora','Fiore','Stella alpina','Leontopodium nivale',300,100,206,.5,0,'La peluria bianca la protegge dal sole forte dell’alta quota.'),
 ('flora','Arbusto','Rododendro ferrugineo','Rhododendron ferrugineum',540,152,205,.65,0,'A inizio estate tinge di rosa interi pendii sopra il bosco.'),
 ('flora','Albero','Larice','Larix decidua',800,274,201,1.45,0,'Una conifera che in autunno diventa dorata e perde gli aghi.'),
 ('fauna','Mammifero','Marmotta alpina','Marmota marmota',1000,224,212,.5,0,'Quando vede un pericolo lancia un fischio e tutta la famiglia corre alla tana.'),
 ('fauna','Rapace','Aquila reale','Aquila chrysaetos',1200,120,118,.65,1,'Sfrutta le correnti d’aria calda e sale in alto quasi senza battere le ali.'),
 ('flora','Rara','Regina delle Alpi','Eryngium alpinum',0,188,208,.65,0,'Un fiore blu metallico, raro e protetto.'),
 ('fauna','Raro','Gipeto','Gypaetus barbatus',0,308,112,.75,1,'Era scomparso dalle Alpi ed è stato riportato dall’uomo. Si nutre di ossa.')]),
('costa','🌊','Costa Mediterranea','Coste e isole italiane',1680,'Macchia profumata davanti al mare',['#48CAE4','#CAF0F8'],['#A7C9B9','#7EA896','#568270'],'0.95','m',[
 ('flora','Erba aromatica','Timo arbustivo','Thymbra capitata',120,52,208,.55,0,'Profuma le garighe assolate. Dai suoi fiori nasce un miele molto aromatico.'),
 ('flora','Arbusto','Rosmarino','Salvia rosmarinus',420,102,206,.6,0,'Cresce spontaneo vicino al mare, anche sulle rocce.'),
 ('flora','Macchia','Corbezzolo','Arbutus unedo',780,156,204,.8,0,'In autunno porta insieme fiori bianchi e frutti rossi.'),
 ('flora','Albero','Pino domestico','Pinus pinea',1140,274,200,1.45,0,'La chioma a ombrello è la sua firma. Le sue pigne danno i pinoli.'),
 ('fauna','Rettile','Lucertola campestre','Podarcis siculus',1420,222,212,.45,0,'Una lucertola molto comune lungo le coste italiane. Ama scaldarsi al sole.'),
 ('fauna','Uccello marino','Gabbiano corso','Ichthyaetus audouinii',1680,122,118,.55,1,'Nidifica lungo le coste del Mediterraneo. Si riconosce dal becco rosso scuro.'),
 ('flora','Rara','Giglio di mare','Pancratium maritimum',0,190,208,.6,0,'Fiorisce sulle dune in piena estate, con il bulbo sepolto in profondità.'),
 ('fauna','Raro','Foca monaca','Monachus monachus',0,320,211,.6,0,'Una delle foche più rare al mondo. Ogni avvistamento in Italia fa notizia.')]),
('savana','🦁','Savana Dorata','Tarangire, Tanzania',2160,'Erba alta, baobab e orizzonti larghi',['#F9E79F','#FCF3CF'],['#D9C584','#BFA65A','#9C823B'],'0.45','s',[
 ('flora','Erba','Erba rossa','Themeda triandra',180,38,208,.65,0,'Una delle erbe più importanti per zebre e gnu. Seccando diventa rossiccia.'),
 ('flora','Succulenta','Aloe della savana','Aloe secundiflora',540,76,206,.6,0,'Conserva l’acqua nelle foglie e offre nettare agli uccelli.'),
 ('flora','Albero','Acacia a ombrello','Vachellia tortilis',980,176,203,1.1,0,'La sua chioma piatta disegna l’orizzonte della savana.'),
 ('flora','Gigante','Baobab africano','Adansonia digitata',1480,280,202,1.5,0,'Nel tronco conserva grandi riserve d’acqua. Può superare i mille anni.'),
 ('fauna','Mammifero','Mangusta striata','Mungos mungo',1840,200,214,.48,0,'Vive in gruppi numerosi che cacciano e crescono i piccoli insieme.'),
 ('fauna','Gigante','Giraffa masai','Giraffa tippelskirchi',2160,124,201,1.0,0,'Le macchie frastagliate sono diverse in ogni animale, come un’impronta.'),
 ('flora','Rara','Giglio fiammante','Gloriosa superba',0,236,208,.6,0,'Si arrampica con la punta delle foglie e apre fiori rossi e gialli.'),
 ('fauna','Raro','Pangolino di Temminck','Smutsia temminckii',0,326,212,.5,0,'L’unico mammifero coperto di scaglie. Se ha paura si chiude a palla.')]),
('deserto','🏜️','Deserto Fiorito','Sahara',2700,'Dune, oasi e fiori dopo la pioggia',['#FBE6C2','#E9B872'],['#E6B87D','#D9A05B','#C2843E'],'0.25','d',[
 ('flora','Erba','Drinn','Stipagrostis pungens',240,50,208,.65,0,'L’erba delle dune: le radici si allargano per metri e fermano la sabbia.'),
 ('flora','Rampicante','Coloquintide','Citrullus colocynthis',720,102,207,.65,0,'Una parente selvatica dell’anguria. I frutti sono amarissimi.'),
 ('flora','Albero','Tamerice senza foglie','Tamarix aphylla',1320,160,203,1.05,0,'Espelle il sale in eccesso. Le radici cercano l’acqua in profondità.'),
 ('flora','Palma','Palma da datteri','Phoenix dactylifera',1920,276,201,1.45,0,'Il cuore delle oasi: alla sua ombra crescono altre piante.'),
 ('fauna','Mammifero','Fennec','Vulpes zerda',2340,222,212,.5,0,'La volpe più piccola del mondo. Le orecchie enormi disperdono il calore.'),
 ('fauna','Rapace','Falco lanario','Falco biarmicus',2700,118,118,.6,1,'Un falco dei luoghi aridi. Spesso caccia in coppia.'),
 ('flora','Rara','Rosa di Gerico','Anastatica hierochuntica',0,190,209,.55,0,'Secca si chiude a pugno. Quando piove si riapre e libera i semi.'),
 ('fauna','Raro','Gatto delle sabbie','Felis margarita',0,322,212,.5,0,'Ha peli folti sotto le zampe per camminare sulla sabbia bollente.')]),
]
out=[]
for lv,(i,ic,nome,luogo,tgt,hint,sky,hills,wat,pre,sp) in enumerate(B,1):
    S=[]
    for k,(kind,st,nm,sci,req,x,y,dim,vola,bio) in enumerate(sp,1):
        S.append(dict(id=f'{pre}{k}',kind=kind,stage=st,name=nm,sci=sci,reqMinutes=req,x=x,y=y,dim=dim,vola=bool(vola),bio=bio))
    out.append(dict(id=i,level=lv,icon=ic,name=nome,luogo=luogo,targetMinutes=tgt,hint=hint,skyColors=sky,hills=hills,waterOpacity=wat,species=S[:6],rare=S[6:]))
js='    const BIOMES_PROGRESSION = [\n'+',\n'.join('      { '+', '.join(f'{k}: {json.dumps(v,ensure_ascii=False)}' for k,v in b.items() if k not in('species','rare'))+',\n        species: [\n'+',\n'.join('          '+json.dumps(s,ensure_ascii=False) for s in b['species'])+'\n        ],\n        rare: [\n'+',\n'.join('          '+json.dumps(s,ensure_ascii=False) for s in b['rare'])+'\n        ] }' for b in out)+'\n    ];\n\n    // Disegni originali delle specie (riquadro 64x64)\n    const DISEGNI = '+json.dumps(json.load(open('/home/claude/w/disegni.json')),ensure_ascii=False)+';\n'
open('/home/claude/w/biomi.js','w').write(js); print(len(js)//1024,'KB',sum(len(b['species']+b['rare']) for b in out))
