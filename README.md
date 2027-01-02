# Cena con delitto

Questa cartella contiene tutto il necessario per organizzare una serata di gioco tra amici, a metà tra una **cena con delitto** e **Lupus in Fabula**:

- un **sito** da proiettare su TV o PC, che fa da regia: negozio, ruota della fortuna, chat, timer;
- un **pacchetto di skill per Claude**, che aiuta il master a preparare storia, moventi, chat e indizi;
- un file **`CLAUDE.md`** con tutte le regole usate per costruire il gioco.

---

## Come funziona il gioco

- **C'è un morto.** Uno dei partecipanti fa il morto e anche il master: non indaga, fa giocare e vende gli indizi.
- **Il morto è stato ucciso da uno dei presenti.** Tutti gli altri sono sospettati, e **ognuno ha un movente** cucito sulla persona vera, così nessuno deve recitare.
- **I moventi sono segreti.** Ognuno conosce solo il proprio, che riceve in privato prima della serata. Gli altri moventi si scoprono solo comprando le chat al negozio.
- **Il killer è uno solo e sa di esserlo.** Può mentire, depistare e spostare i sospetti, e dopo metà serata **può uccidere una seconda persona** per zittire chi si avvicina troppo. 
- **Le prove.** Durante la serata compaiono, a ondate, degli **oggetti fisici**: sono le prove, visibili a tutti. Da sola ogni prova è ambigua.
- **Gli indizi.** A ogni prova sono legati **tre indizi** di importanza crescente, che si comprano al negozio:
  - **15 monete:** indizio ambiguo;
  - **25 monete:** indizio più chiaro;
  - **40 monete:** indizio che spiega, scagionando un innocente o puntando al killer.

  Ogni indizio esiste **in una sola copia ed è privato**: chi lo compra può tenerlo per sé, mostrarlo o mentire su cosa dice.
- **Il finale.** Dopo un dibattito libero, ognuno scrive in segreto **colpevole, arma e movente**, e poi il master rivela la verità.

## Monete e minigiochi

Ognuno parte con **40 monete**. Le monete aumentano vincendo i minigiochi, che danno solo soldi e mai indizi. Al secondo omicidio arriva anche l'**eredità del morto**: 30 monete a testa a chi è ancora in gioco, così nel finale si possono comprare gli indizi decisivi.

Si consigliano **4/5 minigiochi**, ciascuno di **20/30 minuti al massimo** tra gioco, premi, mercato (5 minuti a timer) e chiacchiere. In tutto la serata dura circa **fra le 3 e le 4 ore**. Si consigliano giochi anche anche più brevi di 20 minuti per dare maggiore spazio alla discussione.

I premi sono **a persona**: nei giochi a coppie o a squadre ognuno prende la cifra indicata.

### I tre giochi consigliati

**Kaleidos della stanza** (individuale)
Si estrae una lettera e, a tempo (2-3 minuti), ognuno scrive tutti gli oggetti presenti nella stanza che iniziano con quella lettera. Ogni oggetto che nessun altro ha scritto vale 3 punti, gli altri 1 punto. Vince chi ha più punti.
*Premi:* 45 - 1°, 40 - 2°, 35 - 3°, 30 - 4°, 25 - 5°, 20 - 6°, 15 - 7°, 10 - 8°, ...

**Trivia su Jackbox** (individuale)
Un quiz di cultura generale di [Jackbox Games](https://www.jackboxgames.com/it), in italiano. Si lancia il gioco sullo schermo e ognuno risponde dal telefono collegandosi a [jackbox.tv](https://jackbox.tv) con il codice della stanza. Serve un Party Pack Jackbox con un quiz disponibile in italiano.
*Premi:* come il Kaleidos. 

**LinkedIn o Interpol** (a coppie)
Sullo schermo compare la foto di una persona: ogni coppia decide se è la foto profilo di un professionista su LinkedIn o un ricercato dell'Interpol. Vince la coppia con più risposte giuste. Si gioca gratis dal browser su [linkedin-or-interpol.com](https://linkedin-or-interpol.com).
*Premi:* 45, 35, 25 monete a testa alle prime tre coppie.

## Il negozio e il sito

Le monete si spendono nel **negozio**, gestito dal master tramite il sito:

| Cosa | Prezzo |
|---|---|
| Giro di ruota della fortuna | 15 |
| Indizio su un oggetto (si sceglie l'oggetto) | 15, 25 o 40 |
| Chat di un sospettato (proiettata a tutti) | 20 |
| Ruba un indizio a un altro giocatore | 25, 35 o 55 |
| Seduta spiritica di gruppo (una domanda sì/no) | 60 |
| Seduta spiritica singola (una domanda sì/no) | 100 |

Nelle sedute spiritiche si fa una domanda a un morto, ma non si possono fare domande dirette su chi è il killer o su qual è l'arma.
Nella seduta di gruppo tutti i giocatori sentono la domanda, mentre nella seduta singola solo lo spirito. La risposta (si o no), viene proiettata sullo schermo.

**Per giocare serve un televisore o un PC su cui proiettare il sito**: è lì che si vedono negozio, ruota, chat e annunci. Il sito si apre con un doppio clic su `index.html` o al link: https://amorandi2002.github.io/cena-con-delitto/. Funziona anche senza internet. Il registro degli acquisti e la soluzione restano sul telefono del master, mai sullo schermo.

### Cosa serve, in breve
- TV o PC per il sito, e un telefono per ogni giocatore (per Jackbox)
- gli oggetti delle prove
- indizi stampati su cartoncini col prezzo
- monete finte, per esempio le banconote del Monopoly
- quello che serve per i minigiochi

## Struttura della repo

```
.
├── README.md                 questo file
├── CLAUDE.md                 regole del gioco e struttura dei dati, per Claude
├── .gitignore                esclude da GitHub i file segreti della partita
├── index.html                il sito del gioco (negozio, ruota, chat, timer)
├── dati/
│   ├── ruota.js              spicchi della ruota della fortuna
│   ├── nomi.js               ⚠ da creare: giocatori, chat, moventi
│   ├── Oggetti e ruoli.md    ⚠ da creare: le prove e il loro ruolo vero
│   └── ...                   altri file .md di preparazione (creati con Claude)
├── chat/                     ⚠ da creare: immagini PNG delle chat
├── sfondi/
│   └── ruota della fortuna.jpg   immagine di sfondo della ruota
└── .claude/
    └── skills/               il pacchetto di skill, caricato in automatico da Claude Code
        ├── regista/SKILL.md
        ├── costruzione-delitto/SKILL.md
        ├── domande-personalita/SKILL.md
        ├── creazione-moventi/SKILL.md
        ├── valutazione-moventi/SKILL.md
        ├── scrittura-chat/SKILL.md
        ├── chat-png/SKILL.md
        │   └── scripts/render.py     script che crea gli screenshot WhatsApp
        ├── scrittura-indizi/SKILL.md
        ├── crea-file/SKILL.md
        └── verifica-caso/SKILL.md
```

Cosa sono:
- **`index.html`:** il sito da proiettare. Legge `dati/ruota.js`, `dati/nomi.js` e le immagini in `chat/` e `sfondi/`. Va modificato solo per cambiare prezzi o testi del negozio.
- **`dati/`:** i dati della partita. `ruota.js` è pubblico; gli altri file contengono segreti e restano sul computer del master.
- **`chat/`:** le chat finte in PNG, create con la skill `chat-png`. Accanto possono esserci il testo (`.md`) e il formato per lo script (`.json`).
- **`sfondi/`:** immagini usate dal sito.
- **`.claude/skills/`:** le istruzioni per Claude, spiegate più sotto. La cartella `.claude` è nascosta: su Windows attiva "Elementi nascosti" in Esplora file per vederla.
- **`CLAUDE.md`:** il "manuale" che Claude legge per conoscere le regole del gioco.

### File da aggiungere per far funzionare tutto

Questi file **non sono su GitHub**, perché contengono i segreti della partita (vedi `.gitignore`). Ogni master li crea sul proprio computer, a mano o con la skill `crea-file`:

1. **`dati/nomi.js`**, indispensabile per il sito: senza, il sito non mostra chat né giocatori. Formato:
   ```js
   // Chat: nome sul bottone, immagine da aprire, movente (non mostrato nel sito)
   const CHAT = [
     { "nome": "Anna", "file": "Chat Anna - Luca.png", "movente": "..." },
     { "nome": "Luca", "file": "Chat Luca - Marco.png", "movente": "..." }
   ];
   // Giocatori per la ruota delle squadre, morto compreso
   const GIOCATORI = ["Anna", "Luca", "Marco"];
   ```
2. **La cartella `chat/`** con un'immagine per ogni voce di `CHAT`. Il nome del file deve essere identico a quello scritto in `nomi.js`.
3. **`dati/Oggetti e ruoli.md`**, consigliato: l'elenco delle prove con ondata, a chi sembrano puntare e ruolo vero. Serve al master e alle skill.
4. **I file di preparazione** che le skill creano man mano in `dati/`, come personaggi, delitto, indizi e verifica. Sono facoltativi, perché i dati possono restare anche nella conversazione con Claude.

Per la skill `chat-png` serve anche Python con Playwright: `pip install playwright`, poi `playwright install chromium`.

---

## Preparare la partita con Claude

[Claude](https://claude.ai) non serve durante la serata, ma per **prepararla**: costruire il delitto, scrivere moventi, chat e indizi, e controllare che il caso si possa risolvere.

### Cosa sono le skill

Una **skill** è una cartella con un file `SKILL.md`: istruzioni scritte che insegnano a Claude a fare un lavoro preciso sempre allo stesso modo. Quando chiedi qualcosa che corrisponde a una skill, Claude la legge e segue quelle istruzioni. Non serve saper programmare: sono file di testo.

In `.claude/skills/` ci sono:

| Skill | A cosa serve |
|---|---|
| `regista` | Guida la preparazione in ordine e tiene traccia di cosa manca. **Parti da qui.** |
| `costruzione-delitto` | Sceglie killer e arma tra personaggi e oggetti, dando un voto alle combinazioni |
| `domande-personalita` | Ti fa le domande giuste per capire un personaggio e il suo rapporto col morto |
| `creazione-moventi` | Scrive i moventi e li migliora finché non sono sufficienti |
| `valutazione-moventi` | Dà i voti a moventi e chat e dice come migliorarli |
| `scrittura-chat` | Scrive le chat WhatsApp finte che fanno emergere i moventi |
| `chat-png` | Trasforma una chat in uno screenshot WhatsApp in PNG |
| `scrittura-indizi` | Scrive gli indizi da 15, 25 e 40 per ogni prova, più quelli falsi |
| `crea-file` | Crea `dati/nomi.js` e `dati/Oggetti e ruoli.md` nel formato giusto |
| `verifica-caso` | Check finale: il caso è risolvibile? È troppo facile o troppo difficile? |

`CLAUDE.md` invece raccoglie le regole generali del gioco e dice dove salvare i dati. Tutte le skill lo tengono come riferimento.

### Installare le skill

**Su claude.ai** (sito, app desktop o mobile):
1. Serve l'esecuzione di codice attiva nelle impostazioni, perché le skill la richiedono.
2. Per ogni cartella dentro `.claude/skills/`, crea uno ZIP **della cartella**, non del suo contenuto: dentro lo ZIP deve esserci `nome-skill/SKILL.md`.
3. Vai in **Customize > Skills**, premi **+**, poi **Create skill** e **Upload a skill**, e carica lo ZIP.
4. Attiva la skill nell'elenco. Poi carica anche `CLAUDE.md` nella chat, o in un Progetto, così Claude conosce le regole.

**Con Claude Code** (dal terminale), il modo consigliato: è già tutto configurato.
1. Installa [Claude Code](https://docs.claude.com/en/docs/claude-code/overview).
2. Scarica la repo e aprila con Claude Code:
   ```bash
   git clone https://github.com/amorandi2002/cena-con-delitto.git
   cd cena-con-delitto
   claude
   ```
3. Non serve altro: Claude Code legge da solo `CLAUDE.md` e carica le skill che trova in `.claude/skills/`. Per controllare, chiedigli *"Quali skill hai per la cena con delitto?"*.
4. Claude Code legge e scrive direttamente i file in `dati/` e `chat/`, quindi i dati della partita restano salvati tra una sessione e l'altra.
5. Per creare le immagini delle chat serve Python con Playwright: `pip install playwright`, poi `playwright install chromium`.

Le istruzioni ufficiali sono su [support.claude.com](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Come usarle, passo per passo

1. **Inizia dal regista.** Scrivi, per esempio: *"Voglio organizzare una cena con delitto per 8 amici, aiutami a prepararla."* Claude ti chiederà partecipanti, chi fa il morto, luogo, data e le prove che hai in mente.
2. **Racconta i personaggi.** Più dettagli veri dai (come si conoscono, piccoli attriti, passioni in comune), più i moventi saranno divertenti. Se ti mancano idee, Claude ti fa domande.
3. **Scegli o fai scegliere il killer.** Se hai già deciso, dillo: la tua scelta vale sempre.
4. **Moventi, chat e indizi.** Claude li propone con un voto. Tu correggi, e se preferisci la tua versione si tiene la tua.
5. **Verifica finale.** Prima della serata chiedi: *"Controlla se il caso si può risolvere."*

Nella stessa conversazione non c'è bisogno di ripetere le cose. In una conversazione nuova, i dati salvati in `dati/` e `chat/` permettono a Claude di ripartire da dove eri.

### Modificare skill e regole

- **Le regole del gioco** (prezzi, numero di giochi, tempi, stile delle chat) sono in `CLAUDE.md`: modificalo con un qualsiasi editor di testo.
- **Il comportamento di una skill** è descritto nel suo `SKILL.md`: la parte tra i `---` in alto dice quando usarla, il resto dice cosa fare. Puoi cambiare il testo liberamente, poi ricarica la skill (su claude.ai va ricaricato lo ZIP).
- Puoi anche chiedere a Claude di modificarle: *"Nella skill scrittura-chat aggiungi che le chat devono essere lunghe al massimo 8 messaggi."*

