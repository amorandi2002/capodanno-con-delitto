---
name: scrittura-chat
description: Scrive una chat WhatsApp finta tra due personaggi di una cena con delitto (uno dei due può essere il morto) per far emergere il movente di un giocatore, la valuta e la corregge finché non è sufficiente; valuta anche le chat scritte dall'utente. Usala quando servono chat, messaggi o screenshot finti come prove o indizi del gioco.
---

# Scrittura delle chat

Nel gioco c'è **una chat per ogni giocatore**: chi la compra al negozio sceglie di chi, e la chat viene proiettata a tutti. Ogni chat serve a **far emergere il movente di quel giocatore**.

**I moventi non vengono rivelati a tutti:** ognuno conosce solo il proprio, dal messaggio privato. Per gli altri giocatori la chat è l'unico modo per scoprirlo, quindi il movente deve emergere in modo chiaro, anche senza spiegazioni.

## Prima di scrivere

1. Leggi `dati/delitto.md` e i file `dati/personaggi/<nome>.md` dei due personaggi. Se mancano movente o personalità, usa prima `domande-personalita` e `creazione-moventi`.
2. Chiedi all'utente di chi è il movente da far emergere, se non l'ha già detto.
3. **Chiedi sempre queste tre cose** e salvale in cima al file della chat:
   - **Di chi è il telefono**, cioè da quale lato vediamo la chat (le bolle verdi).
   - **La data e l'ora**, prima della festa. Può anche essere pochi minuti prima, se il movente nasce lì.
   - **Come viene chiamato il morto** in quella chat: nome, soprannome, cognome, con o senza articolo. Cambia da persona a persona, e sbagliarlo rende la chat finta.

## Regole della chat

- **Le chat non scagionano mai nessuno.** Possono rafforzare un sospetto, non toglierlo: per scagionare ci sono gli indizi.
- **La chat del killer non deve tradirlo.** Mostra il movente, ma niente frasi che diventano una confessione una volta nota la soluzione. Va bene un'ambiguità che si rilegge alla fine ("tanto prima o poi si risolve").
- Se l'altro personaggio **non è il morto** e i moventi dei due sono legati, può emergere anche il movente del secondo, ma il centro della chat resta il giocatore scelto.
- Da **6 a 12 messaggi**, con gli orari, più di un messaggio di fila quando è naturale.
- Naturale e parlata: niente spiegazioni del movente messe in bocca ai personaggi. Il movente si capisce da come ne parlano.
- Se scrive il morto e l'utente non ha dato altre indicazioni, segui lo stile del morto in `dati/partita.md` (per esempio: risate scritte "ahahah", minuscolo e senza emoji che ridono).
- Niente "ultimo accesso" o altri dettagli che rivelano quando è stata scritta.

## Il ciclo

1. Scrivi la chat.
2. Valutala con `valutazione-moventi` (sezione chat).
3. Se la media è sotto 6, correggi e rivaluta, **al massimo 3 volte**. Poi mostra la chat all'utente con il voto finale.

**Mostra sempre il testo prima.** L'immagine PNG si fa con `chat-png` solo dopo l'ok dell'utente. Se l'utente corregge una riga, cambia solo quella.

Se l'utente propone una sua chat, valutala. Se è sotto 6 proponi suggerimenti, ma se preferisce la sua **si tiene la sua**.

## Cosa salvare

`chat/<telefono>-<altro>.md`:

```markdown
# Chat <telefono> – <altro>
- Telefono di: ...
- Data: 26 dicembre 2026
- Il morto viene chiamato: "Mora" (senza articolo)
- Movente che fa emergere: ...
- Voto: ...

**22:07 <telefono>:** ...
**22:09 <altro>:** ...
```
