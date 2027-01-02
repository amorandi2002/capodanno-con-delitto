---
name: verifica-caso
description: Check finale di una cena con delitto prima della serata; controlla tutte le strade possibili per verificare che il caso sia risolvibile, che il killer non sia troppo facile, che ogni innocente possa essere scagionato o resti in piedi apposta, e che le monete bastino per gli indizi decisivi. Usala quando il gioco è pronto o quasi, o quando l'utente chiede "funziona?", "si capisce chi è?", "è troppo facile o troppo difficile?".
---

# Verifica del caso

È l'ultimo controllo prima della serata. Nella prima edizione nessuno ha trovato il killer: questa skill serve a capire in anticipo se succederà.

Leggi tutti i file della partita in `dati/` e `chat/`: `dati/delitto.md`, `dati/personaggi/*.md`, `dati/Oggetti e ruoli.md`, `dati/indizi.md`, `chat/*.md`, e, se c'è, il regolamento con monete e negozio.

## Controlli

### 1. Strade verso il killer
- Elenca ogni strada, cioè una catena di indizi che porta al killer, con prova, prezzo e ondata di ogni passo.
- **Ne servono almeno 3.** Verifica che nessuna si possa chiudere prima delle ultime ondate.
- Per ogni strada chiediti: se il killer compra o fa sparire uno di questi indizi, la strada muore? Almeno **una strada deve sopravvivere al depistaggio**, grazie al dettaglio decisivo.

### 2. Ogni innocente
Per ogni personaggio indica:
- cosa lo rende sospetto (movente, chat, indizi)
- cosa lo scagiona e quando
- uno o due innocenti devono restare **in piedi fino alla fine, apposta**. Se ce ne sono di più, il caso è troppo aperto; se non ce n'è nessuno, è troppo chiuso.

### 3. Coerenza
- Indizi che si contraddicono tra loro o con `dati/delitto.md`.
- Chat che scagionano qualcuno, o chat del killer che lo tradiscono.
- Indizi falsi che puntano al killer o che sono troppo simili al vero.
- Cose che gli indizi danno per vere ma che vanno fatte succedere alla festa (chi si siede dove, chi versa da bere, una foto da scattare): elencale come **cose da preparare**.

### 4. Difficoltà
- **Una partita simulata:** immagina 7 giocatori che comprano indizi a caso e dimmi a che ondata, in media, il killer diventa il sospettato numero uno.
- **Dai soli moventi** si capisce il killer? Usa il voto complessivo di `valutazione-moventi`.

### 5. Soldi, se c'è il regolamento
- Costo totale di indizi e chat rispetto alle monete in circolo: va bene tra 1,5 e 2 volte.
- Monete disponibili **dopo l'ultima ondata**: bastano per comprare i 40 decisivi?

## Esito

Scrivi `dati/verifica.md` con:
- **Verdetto:** pronto / pronto con ritocchi / da rivedere
- tabella delle strade verso il killer
- tabella dei personaggi (sospetto, scagionato da, resta in piedi)
- problemi trovati, ognuno con la skill da usare per risolverlo
- lista delle cose da far succedere alla festa

Mostra all'utente il verdetto e i problemi. Se ne ha corretto qualcuno, ripeti la verifica.
