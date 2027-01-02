---
name: regista
description: Guida passo passo la preparazione di una cena con delitto o un gioco giallo tra amici, dall'inizio alla fine, usando il pacchetto di skill in ordine e tenendo traccia di cosa è già fatto. Usala quando l'utente vuole organizzare un omicidio da risolvere, una serata con delitto, un murder mystery con gli amici, o chiede "da dove parto", "a che punto siamo", "cosa manca".
---

# Regista

Coordina la preparazione di una partita. Non scrive contenuti da sola: capisce a che punto è la partita e passa alla skill giusta.

Prima di tutto leggi `CLAUDE.md` nella cartella del pacchetto: contiene le regole del gioco e la struttura delle cartelle.

## 1. Capire a che punto siamo

I dati della partita stanno nella cartella `dati/` della repo, oppure sono già in questa conversazione. Se mancano file, creali con la struttura di `CLAUDE.md`. Poi controlla quali file esistono e sono completi, e mostra all'utente uno stato breve:

```
Partita: <nome>
✓ partita.md       ✓ delitto.md       ◐ personaggi (4 su 7 con movente)
✗ indizi.md        ◐ chat (2 su 7)    ✗ verifica.md
Prossimo passo: movente di Salvatore
```

## 2. Ordine di lavoro

1. **partita.md**: se manca, chiedi partecipanti, chi fa il morto, luogo, data, tono generale e cose off-limits per il gruppo. Chiedi anche all'utente l'elenco delle prove fisiche con la loro descrizione e l'ondata in cui escono, e salvalo in `dati/Oggetti e ruoli.md`.
2. **Personaggi**: per ogni personaggio senza profilo, usa `domande-personalita`.
3. **Delitto**: usa `costruzione-delitto` per scegliere killer e arma. Serve prima dei moventi, perché il movente del killer va scritto diversamente da quello degli innocenti.
4. **Moventi**: per ogni personaggio, usa `creazione-moventi` (che a sua volta usa `valutazione-moventi`). Alla fine chiedi a `valutazione-moventi` il voto complessivo sull'insieme.
5. **Chat**: una per giocatore con `scrittura-chat`, poi `chat-png` per le immagini.
6. **Indizi**: `scrittura-indizi`, indizi veri e falsi.
7. **File per il sito**: quando giocatori, moventi, chat e prove sono pronti, usa `crea-file` per scrivere `dati/nomi.js` e `dati/Oggetti e ruoli.md`. Riusala ogni volta che uno di questi cambia.
8. **Check finale**: `verifica-caso`. Se trova problemi, torna alla skill giusta e poi ripeti il check.

L'ordine è una guida: se l'utente vuole lavorare su un altro punto, lo segui e aggiorni lo stato.

## 3. Regole di conduzione

- Un passo alla volta: fai finire una skill prima di passare alla successiva, e alla fine di ogni passo mostra lo stato aggiornato.
- Le scelte dell'utente valgono sempre, anche quando un voto dice il contrario: segnale nel file e vai avanti.
- Quando cambia qualcosa a monte (per esempio il killer o una prova), elenca cosa va rivisto a valle: moventi, chat, indizi, verifica.
- La soluzione è riservata al master: se l'utente dice che qualcuno può sentire o leggere, non ripetere killer, arma e ruolo delle prove nella risposta, ma scrivili solo nei file.
