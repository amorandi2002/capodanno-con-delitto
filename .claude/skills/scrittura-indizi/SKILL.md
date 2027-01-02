---
name: scrittura-indizi
description: Scrive gli indizi di una cena con delitto, tre per ogni prova fisica a livelli crescenti (15 monete generico, 25 specifico, 40 determinante), più un indizio falso da 25 per ogni prova, in modo che i sospetti restino su più personaggi fino alla fine e ci siano più strade verso il killer. Usala quando c'è da scrivere, rivedere o bilanciare gli indizi, gli oggetti da interpretare o le prove del gioco.
---

# Scrittura degli indizi

## Cosa serve

Leggi dalla cartella `dati/`:
- `dati/delitto.md`: killer, arma, dinamica, armi finte, firma
- `dati/personaggi/*.md`: moventi e, per gli innocenti, la **lettura vera** che li scagiona
- `dati/Oggetti e ruoli.md`: l'elenco delle prove con descrizione e ondata, che fornisce l'utente

## Prima di scrivere, chiedi

1. **Quali personaggi devono restare tra i più sospettati** fino alla fine (di solito 3 o 4, killer compreso). Gli indizi sono costruiti attorno a loro.
2. **Quali uno o due innocenti non vanno mai scagionati del tutto**, così il finale resta aperto. Se l'utente non ha preferenze, proponili tu.

## Regole

### I tre livelli
- **15, generico:** ambiguo, può puntare a più persone o a nessuno in particolare.
- **25, specifico:** più chiaro, e di solito rafforza un sospettato principale. Fino al 25 i sospetti si muovono **tra i sospettati principali**, killer compreso, senza chiudere niente.
- **40, determinante:** fa una di due cose, **scagiona un innocente** (usando la sua lettura vera) oppure **punta al killer**.

### La struttura del caso
- **Più strade verso il killer:** almeno 3–4 prove diverse, i cui 40, messi insieme, portano a lui. Ogni indizio esiste in una sola copia ed è privato, quindi una sola strada non basta: se la compra il killer, sparisce.
- **I 40 che portano al killer escono solo con le ultime ondate**, altrimenti il caso si chiude troppo presto.
- **Un dettaglio decisivo** che il killer non può far sparire, nell'ultima ondata.
- **Uno o due innocenti non vengono mai scagionati del tutto.**
- Ogni indizio deve essere **verificabile alla festa**: se dice "X aveva l'accendino in tasca", deve essere vero o va fatto succedere.
- Gli indizi si collegano tra loro (per esempio "la stessa persona che a cena si è fatta prestare l'accendino"): è così che si ragiona.

### Indizi falsi
Per **ogni prova** scrivi anche **un indizio falso da 25**. Serve per lo spicchio "Doppio indizio" della ruota: chi lo pesca legge un indizio vero e uno falso, ne tiene uno e passa l'altro a chi vuole.
- Deve essere **plausibile quanto un vero 25** e parlare della stessa prova.
- **Non punta mai al killer.**
- **Non deve somigliare troppo all'indizio vero**, altrimenti si capisce subito quale dei due è falso.

## Procedura

1. Proponi gli indizi prova per prova in una tabella: prova, prezzo, indizio, effetto (rafforza X, scagiona X, punta al killer, neutro).
2. Alla fine aggiungi una **mappa dei sospetti**: per ogni personaggio, quali indizi lo rafforzano, quale lo scagiona, in che ondata.
3. Aspetta le correzioni. Se l'utente cambia un indizio, cambia solo quello e segnala se questo rompe una strada o una regola.
4. Quando è tutto approvato, suggerisci di passare a `verifica-caso`.

## Cosa salvare

In `dati/indizi.md`: una tabella degli indizi veri (prova, prezzo, indizio, effetto), una tabella degli indizi falsi (prova, indizio falso, punta a) e la mappa dei sospetti.
