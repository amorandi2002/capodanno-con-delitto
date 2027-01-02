---
name: costruzione-delitto
description: Sceglie il killer e l'arma del delitto migliori per una cena con delitto tra amici, partendo dall'elenco dei personaggi e degli oggetti, dando un voto alle combinazioni e migliorandole in 3 giri; costruisce poi dinamica, armi finte, firma del killer e secondo omicidio. Usala quando l'utente deve decidere chi è l'assassino, con cosa uccide o come avviene il delitto.
---

# Costruzione del delitto

Decide **chi uccide, con cosa e come**, e lo scrive in `dati/delitto.md`. È la base di tutto il resto, quindi va fatta bene e con calma.

## Cosa serve

Leggi dalla cartella `dati/`:
- `dati/partita.md`: chi fa il morto e quando avviene il delitto
- `dati/personaggi/*.md`: chi sono e che legame hanno col morto
- `dati/Oggetti e ruoli.md`: tutti gli oggetti, con quelli che possono essere armi segnati in modo esplicito

Se mancano le possibili armi, chiedi all'utente quali oggetti potrebbero esserlo. Chiedi anche se ha già una preferenza per il killer o per l'arma.

## Se l'utente ha già scelto

Se l'utente indica un killer o un'arma, **quella scelta è vera e non si discute**. Valuta e ottimizza solo la parte libera: per esempio, con il killer deciso cerchi l'arma migliore per lui.

## Se l'utente non ha preferenze

### Criteri di voto (da 1 a 10)

Per ogni combinazione killer + arma dai un voto su:
- **Plausibilità:** il personaggio può usare quell'arma in quel momento della serata senza che sia assurdo?
- **Nascondibilità:** il killer può restare sospettato tra tanti fino alla fine? Un killer troppo ovvio o con un movente troppo forte vale poco.
- **Giocabilità:** il killer è una persona che se la sente di mentire e depistare tutta la sera? Se non lo sai, chiedilo.
- **Tracce:** l'arma permette più strade di indizi verso il killer e una "firma", cioè oggetti piazzati sugli altri?
- **Armi finte:** restano altri oggetti che possono sembrare l'arma e poi cadere?

Il voto della combinazione è la media dei criteri.

### Tre giri

1. **Primo giro:** proponi 3–5 combinazioni, ciascuna con i voti e una riga di motivazione.
2. **Secondo giro:** prendi le 2 migliori, correggi i loro punti deboli (per esempio cambia il momento del delitto o aggiungi una firma) e rivaluta.
3. **Terzo giro:** sulla migliore fai un ultimo miglioramento e dai il voto finale.

Mostra all'utente la tabella dei tre giri e la scelta finale. L'utente può cambiare: la sua scelta vince.

## Cosa scrivere in dati/delitto.md

- **Killer** e **arma vera**
- **Dinamica:** momento, come avviene, perché nessuno se ne accorge, perché gli alibi sono deboli per tutti
- **Armi finte:** per ognuna, perché sembra l'arma e cosa la fa cadere
- **Firma del killer:** oggetti che piazza sugli altri per sviare (per esempio: un accendino preso in prestito, un ciondolo nella giacca di un altro, una foto scarabocchiata)
- **Dettaglio decisivo:** la prova che il depistaggio non può far sparire
- **Cose da far succedere prima del delitto**, per esempio a cena (dove si siede il killer, cosa si fa prestare), e chi va avvisato in segreto
- **Secondo omicidio:** quando e come, e perché serve al killer
