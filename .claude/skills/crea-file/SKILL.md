---
name: crea-file
description: Crea o aggiorna i file di dati che servono al sito e al master di una cena con delitto, cioè dati/nomi.js (giocatori, chat, moventi) e dati/Oggetti e ruoli.md (prove, ondate, ruolo vero), nel formato esatto che il sito legge. Usala dopo che l'utente ha dato nomi, moventi e prove, quando cambia un giocatore, una chat o un oggetto, o quando il sito non mostra chat o giocatori.
---

# Crea file

Scrive i due file di dati della partita nella cartella `dati/` della repo, accanto a `index.html`. Sono esclusi da git (vedi `.gitignore`) perché contengono i segreti: restano solo sul computer del master.

## Cosa serve

Prendi i dati dalla conversazione o dai file già salvati (`dati/personaggi/*.md`, `dati/delitto.md`, `chat/`):
- l'elenco dei giocatori, **morto compreso**
- per ogni sospettato: il movente e la chat che lo fa emergere (chi sono i due interlocutori)
- l'elenco delle prove: descrizione, ondata, a chi sembrano puntare e ruolo vero
- killer, arma vera e armi finte

Se manca qualcosa, chiedilo. Non inventare moventi o ruoli: quelli si scrivono con le altre skill.

## 1. dati/nomi.js

Il sito lo carica con `<script src="dati/nomi.js">` e legge due costanti, `CHAT` e `GIOCATORI`. Scrivilo **esattamente** in questa forma:

```js
/*
NOMI USATI DAL SITO - come modificarli:
- lascia le virgolette "..." e la virgola tra una voce e l'altra;
- dopo aver salvato, ricarica la pagina.
*/

// Chat: nome sul bottone, immagine che si apre e movente del personaggio
// (il movente non si vede nel sito: è il riferimento per il master e per le skill)
const CHAT = [
  { "nome": "Anna", "file": "Chat Anna - Luca.png", "movente": "Frase breve in terza persona" },
  { "nome": "Luca", "file": "Chat Luca - Marco.png", "movente": "..." }
];

// Spicchi della ruota per la selezione squadre
const GIOCATORI = [
  "Anna",
  "Luca",
  "Marco"
];
```

Regole:
- **Una voce `CHAT` per ogni sospettato**, in ordine alfabetico. Il morto non ha una chat sua.
- `nome` è il sospettato di cui la chat fa emergere il movente: è il nome che compare sul bottone.
- `file` è il nome **identico**, spazi e maiuscole compresi, di un'immagine nella cartella `chat/`. Di solito è `Chat <Telefono> - <Altro>.png`, come lo crea `chat-png`. Se l'immagine non c'è ancora, scrivi il nome previsto e segnalalo.
- `movente` è una frase breve in terza persona, per il master. Il sito non la mostra.
- `GIOCATORI` contiene **tutti**, morto compreso: servono per la ruota delle squadre.
- Usa sempre le virgolette doppie; dentro i testi usa « » invece delle virgolette doppie, così il file resta valido.

### Controllo
Dopo averlo scritto, verifica che sia valido:

```bash
node -e 'eval(require("fs").readFileSync("dati/nomi.js","utf8")+";console.log(CHAT.length, GIOCATORI.length)")'
```

Poi controlla che ogni `file` esista in `chat/`. Se Node non c'è, rileggi il file a mano cercando virgole e virgolette mancanti.

## 2. dati/Oggetti e ruoli.md

È il promemoria riservato al master. Formato:

```markdown
# Oggetti e ruolo nel gioco

Riservato al master.

- **<Nome della prova>** (ondata 1 · inizio). Sembra puntare a: <chi>. Ruolo vero: <cosa è davvero>.
- **<Nome della prova>** (ondata 2 · dopo il round 2). Sembra puntare a: <chi>. Ruolo vero: <...>.
- **<Nome della prova>** (ondata 3 · secondo omicidio). Sembra puntare a: <chi>. Ruolo vero: <...>.

Arma vera: <arma>. Armi finte: <elenco>.
```

Regole:
- Una riga per prova, **in ordine di ondata**.
- Il momento dell'ondata va scritto in parole (inizio, dopo il round 2, secondo omicidio), come nella scaletta.
- "Sembra puntare a" dice chi sembra colpevole a prima vista. "Ruolo vero" dice cosa rivela la prova alla fine: se scagiona qualcuno, se è una firma del killer, se è l'arma.
- Se ci sono prove secondarie che arrivano solo tramite un indizio (per esempio una foto citata in un 40), aggiungile in fondo con la nota "(indizio da 40 di <prova>)".

## Dopo

- Dì all'utente dove sono i file e cosa contengono, **senza ripetere ad alta voce killer e ruoli** se qualcuno può sentire.
- Ricordagli di ricaricare il sito per vedere le chat.
- Se cambia un giocatore, una chat o una prova, riusa questa skill per aggiornare i file, cambiando solo le voci interessate.
