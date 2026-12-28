---
name: anonimizza-dati
description: Toglie i dati personali da un testo (email, codici fiscali, telefoni, IBAN, indirizzi, nomi di persona) prima di incollarlo in ChatGPT, Claude o un altro chatbot, e permette di rimetterli dopo. Usalo quando l'utente chiede di anonimizzare, pseudonimizzare, "togliere i dati personali", "rendere anonimo" un testo, una mail, un preventivo o un documento.
---

# Anonimizza dati

Creato da Amir Piccardo (DPO, PIC AI). Serve a rispettare la minimizzazione dei dati (art. 5 GDPR) quando si usa un chatbot: si incolla il testo senza dati personali e si rimettono i dati solo alla fine, sul proprio computer.

## Come lavorare

1. Chiedi il testo, se l'utente non l'ha già dato. Se è in un file, leggilo.
2. Esegui lo script, che non usa internet:
   `python "${CLAUDE_PLUGIN_ROOT}/scripts/anonimizza.py" <file> --mappa`
   (su Mac/Linux usa `python3`; serve Python 3.10 o successivo)
   Se il testo è nella chat, salvalo prima in un file temporaneo.
3. Lo script non riconosce in modo affidabile i **nomi di persona** e i nomi di aziende individuali. Leggi il risultato e trova tu i nomi rimasti: persone, nomi di ditte individuali che contengono un nome e cognome, soprannomi. Poi rilancia lo script con `--nomi "Nome Cognome,Altro Nome"`.
4. Controlla anche i dati indiretti che permettono di riconoscere qualcuno: ruoli unici ("il direttore della filiale di Savona"), dati sanitari, condanne, numeri di pratica. Proponi all'utente di generalizzarli (es. "un dipendente", "una filiale in Liguria").
5. Restituisci all'utente:
   - il **testo anonimizzato**, pronto da incollare;
   - la **mappa** segnaposto → dato reale, con l'avviso di **non incollarla** nel chatbot;
   - l'elenco di quello che hai generalizzato a mano.
6. Se l'utente ti porta la risposta del chatbot con i segnaposto, rimetti i dati veri usando la mappa.

## Regole
- Non inviare mai il testo originale a servizi esterni: lo script lavora solo in locale.
- I segnaposto sono coerenti: lo stesso dato ha sempre lo stesso segnaposto, così il chatbot capisce i collegamenti.
- Anonimizzare così è una pseudonimizzazione: riduce il rischio ma non lo azzera. Per dati sanitari, giudiziari o di minori consiglia di non usare chatbot pubblici, oppure di usare una versione aziendale con DPA.
- Rispondi in italiano, in modo semplice.
