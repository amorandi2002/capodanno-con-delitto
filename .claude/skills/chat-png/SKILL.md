---
name: chat-png
description: Trasforma una chat scritta (da scrittura-chat o incollata dall'utente) in un'immagine PNG che sembra uno screenshot di WhatsApp, e la salva nella cartella chat della partita. Usala quando l'utente vuole lo screenshot, l'immagine o il PNG di una chat finta, o vuole stampare le chat del gioco.
---

# Chat in PNG

Trasforma una chat in uno screenshot WhatsApp con lo script `scripts/render.py` (HTML renderizzato con Playwright, 390 px di larghezza a risoluzione 3x).

## Passi

1. **Parti dal testo approvato.** Se la chat viene da `scrittura-chat`, usa solo una versione che l'utente ha già approvato. Se la incolla l'utente, chiedigli di chi è il telefono, se non è chiaro.
2. **Scrivi il JSON** accanto al file `.md`, in `chat/<telefono>-<altro>.json`:

   ```json
   {"contact": "Francesca", "date": "26 dicembre 2026", "messages": [
     {"from": "me",   "time": "22:07", "text": "..."},
     {"from": "them", "time": "22:09", "text": "..."}
   ]}
   ```

   - `contact` è il nome che compare in alto, cioè la persona con cui si parla.
   - `me` è il proprietario del telefono: bolle verdi a destra con le spunte blu.
   - Copia i testi parola per parola dal `.md`, emoji comprese.
3. **Renderizza:**

   ```bash
   pip install playwright && playwright install chromium   # solo la prima volta
   python3 .claude/skills/chat-png/scripts/render.py chat/<file>.json "chat/Chat <Telefono> - <Altro>.png"
   ```

4. **Controlla l'immagine** aprendola: i testi non devono essere tagliati e le emoji devono vedersi. Poi mostrala all'utente.

## Note

- Lo screenshot non ha "ultimo accesso" né stato online, apposta: non deve rivelare quando è stato fatto.
- Se le emoji escono come quadratini, installa un font emoji, per esempio `fonts-noto-color-emoji` su Linux.
- Le immagini vanno tutte nella cartella `chat/` in cima alla repo: è lì che le legge il sito.
