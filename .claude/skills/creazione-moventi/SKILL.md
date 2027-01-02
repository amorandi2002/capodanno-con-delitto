---
name: creazione-moventi
description: Scrive il movente di un personaggio di una cena con delitto tra amici partendo dalla sua personalità, lo fa valutare e lo migliora finché non raggiunge la sufficienza; valuta anche i moventi proposti dall'utente. Usala quando c'è da inventare, riscrivere o sistemare il movente di uno o più sospettati.
---

# Creazione dei moventi

## Prima di scrivere

1. Leggi `dati/personaggi/<nome>.md` e `dati/delitto.md`: devi sapere se il personaggio è il killer.
2. Se la personalità non è chiara, usa `domande-personalita` finché non lo è. L'utente deve aver dato una descrizione vera del personaggio: non inventare tratti che non ti ha dato.

## Il ciclo

```
movente = scrivi(personalità)
voto, suggerimenti = valutazione-moventi(movente)
tentativi = 1
while voto < 6 and tentativi < 3:
    movente = scrivi(personalità, suggerimenti)
    voto, suggerimenti = valutazione-moventi(movente)
    tentativi += 1
if voto < 6:
    mostra i tre tentativi all'utente e chiedigli come procedere
```

Mostra all'utente il voto di ogni tentativo, in breve, così vede il percorso, e alla fine il movente scelto.

I tentativi sono al massimo 3: se dopo tre volte il voto è ancora sotto 6, di solito manca un'informazione sul personaggio, e chiederla all'utente è meglio che insistere.

## Come scrivere un movente

- **Parte da una cosa vera** del personaggio o del suo rapporto col morto, e la esagera per gioco.
- **Per un innocente**, prevedi già la **lettura vera** che lo scagionerà, e scrivila nel file: servirà per l'indizio da 40.
- **Per il killer**, il movente è solido ma non deve spiccare sugli altri. Spesso funziona una cosa nota a tutti come gag, che proprio per questo nessuno prende sul serio.
- Tono scherzoso e mai crudele, nel rispetto degli off-limits.

## Se il movente lo propone l'utente

Valutalo con `valutazione-moventi`. Se è sotto 6, proponi le correzioni e una versione alternativa. Se l'utente preferisce comunque il suo, **si tiene il suo**: segna nel file che è stato scelto dall'utente e vai avanti.

## Cosa salvare

Se `dati/nomi.js` esiste già, aggiorna il movente del personaggio con la skill `crea-file`. Nel profilo aggiungi a `dati/personaggi/<nome>.md`:

```markdown
## Movente
<testo>
- Lettura vera (come si scagiona): ...   # solo per gli innocenti
- Voti: originalità X, credibilità X, coerenza X, via d'uscita X → media X
- Scelto da: utente / proposta accettata
```
