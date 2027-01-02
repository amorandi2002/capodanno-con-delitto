# Cena con delitto tra amici: regole del gioco

Questo file raccoglie le regole con cui è stata costruita la "Cena con delitto" (31 dicembre 2026) e serve a rifare un gioco dello stesso tipo. Leggilo prima di lavorare su una nuova partita.

## Il pacchetto di skill

In questa repo c'è un pacchetto di skill per preparare il gioco. Si parte da **`regista`**, che dice in che ordine usarle.

| Skill | A cosa serve |
|---|---|
| `regista` | Guida la preparazione dall'inizio alla fine, in ordine, e sa a che punto è la partita |
| `costruzione-delitto` | Sceglie killer e arma vera tra personaggi e oggetti, con voti e 3 giri di miglioramento |
| `domande-personalita` | Fa le domande giuste per capire un personaggio e il suo legame col morto |
| `creazione-moventi` | Scrive il movente di ogni personaggio e lo migliora finché non è sufficiente |
| `valutazione-moventi` | Dà i voti a moventi e chat (originalità, credibilità, coerenza, via d'uscita) |
| `scrittura-chat` | Scrive la chat finta che fa emergere il movente di un giocatore |
| `chat-png` | Trasforma una chat in uno screenshot WhatsApp in PNG |
| `scrittura-indizi` | Scrive gli indizi da 15, 25 e 40 per ogni prova, più un indizio falso per prova |
| `crea-file` | Scrive `dati/nomi.js` e `dati/Oggetti e ruoli.md` nel formato che legge il sito |
| `verifica-caso` | Check finale: il caso si può risolvere? Chi resta in piedi e perché? |

Le skill stanno nella cartella `.claude/skills/` di questa repo, dove Claude Code le trova in automatico. Nella serata vera ha vinto il killer, perché nessuno l'ha scoperto: per questo le regole qui sotto e `verifica-caso` insistono su più strade verso il killer e su abbastanza soldi nel finale.

## Dove si salvano i dati

I dati della partita si possono tenere nella conversazione con Claude, oppure in file dentro la cartella `dati/` di questa repo:

```
dati/
├── nomi.js               # usato dal sito: giocatori, chat, moventi
├── ruota.js              # usato dal sito: spicchi della ruota
├── Oggetti e ruoli.md    # prove, ondata, a chi sembrano puntare, ruolo vero (solo master)
├── partita.md            # partecipanti, chi fa il morto, luogo, data, tono, cose off-limits
├── delitto.md            # killer, arma vera, dinamica, armi finte, firma del killer, secondo omicidio
├── personaggi/<nome>.md  # profilo, legame col morto, movente, lettura vera, voti
├── indizi.md             # indizi veri 15/25/40 e indizi falsi, per prova
└── verifica.md           # esito del check finale
chat/
├── <a>-<b>.md            # testo della chat approvato
├── <a>-<b>.json          # stessa chat nel formato di chat-png
└── Chat <A> - <B>.png    # immagine mostrata dal sito
```

Ogni skill legge quello che le serve da questi file prima di fare domande: se un'informazione è già scritta, non va chiesta di nuovo.

I file `.md` sono esclusi da git (vedi `.gitignore`), così i segreti della partita restano sul computer del master. Fanno eccezione README, questo file e le skill.

## Regole del gioco

### Struttura

- Un giocatore fa **il morto e il master** (in questa edizione il fantasma): non indaga, fa giocare, vende gli indizi.
- Gli altri sono tutti sospettati. **Nessuno recita:** i moventi sono cuciti sulle persone vere, esagerati per gioco.
- **Il killer sa di esserlo** e gioca attivamente: mente, depista, sposta i sospetti. Glielo dice il master, in privato.
- Ogni giocatore indaga da solo e alla fine accusa in segreto **colpevole, arma e movente**.
- Il killer può fare un **secondo omicidio** verso la fine, per zittire chi si avvicina: la vittima esce dal gioco.
- Tutto è preparato prima: durante la serata non si scrive nulla.

### Moventi

- **I moventi non vengono rivelati a tutti.** Ognuno riceve solo il proprio, in privato; per scoprire quelli degli altri bisogna comprare e leggere le chat.
- Ogni innocente ha un movente credibile **e una via d'uscita**: una lettura vera che lo scagiona (esempio: la "pausa" del profilo Instagram sembrava un litigio, era l'attesa per il lancio di un gioco).
- Il movente del killer è solido ma **non il più evidente**: dai soli moventi non si deve capire chi è.
- Tono scherzoso e mai crudele. Alla persona va chiesto cosa è off-limits, e il messaggio privato col movente finisce con "se qualcosa non ti va dimmelo".
- Se l'utente preferisce il suo movente anche con un voto basso, si tiene il suo.

### Prove e indizi

- Le prove sono **oggetti fisici pubblici** che escono **a ondate** durante la serata.
- Gli indizi si comprano al negozio in tre livelli: **15** (ambiguo), **25** (più chiaro), **40** (spiega). Chi compra sceglie l'oggetto.
- **Ogni indizio esiste in una sola copia ed è privato**: chi lo compra può tenerlo, mostrarlo o mentire.
- Fino al 25 gli indizi muovono i sospetti tra i sospettati principali. **Un 40 o scagiona un innocente o punta al killer.**
- Servono **più strade verso il killer** (almeno 3–4), e i 40 che la incastrano escono solo nelle ultime ondate.
- Uno o due innocenti **non vengono mai del tutto scagionati**, così il finale resta aperto.
- Ci deve essere un **dettaglio decisivo** che il depistaggio del killer non può far sparire.
- Ogni prova ha anche **un indizio falso da 25**, per lo spicchio "Doppio indizio" della ruota. Nessun indizio falso punta al killer.

### Chat

- Una chat per ogni giocatore, comprabile al negozio: chi compra sceglie di chi, e la chat viene **proiettata a tutti**.
- La chat è l'unico modo per scoprire il movente di quel giocatore, quindi deve farlo emergere in modo chiaro. **Le chat non scagionano mai nessuno**, e **quella del killer non deve tradirlo**.
- Prima di scriverla vanno chiesti: **di chi è il telefono**, **la data** (prima della festa) e **come viene chiamato il morto** in quella chat (in questa edizione: "Mora", "il Mora" o "Morandi", a seconda di chi parla).
- Quando scrive il morto, le risate sono "ahahah", minuscolo e attaccato, senza emoji che ridono.
- Si mostra sempre prima il testo in chat; il PNG si fa solo dopo l'ok. Niente "ultimo accesso".

### Economia e serata (lezioni imparate)

La prima edizione è durata 6 ore invece di 3 e il master ha dovuto regalare soldi. Per questo:
- al massimo **5 giochi**, round da **30 minuti** al massimo, mercato a timer di 5 minuti
- le monete in circolo devono essere circa **1,5–2 volte** il costo totale di indizi e chat
- la ruota della fortuna deve avere **valore medio leggermente positivo**
- nel finale (dopo il secondo omicidio) servono abbastanza monete per comprare i 40 decisivi: in questa edizione c'è l'"eredità del morto"
- le sedute spiritiche non accettano domande dirette su killer o arma

## Stile

- Tutto in italiano, informale.
- Niente prefissi inutili nei nomi dei file e dei documenti.
- Quando l'utente corregge una cosa puntuale, si cambia solo quella.
