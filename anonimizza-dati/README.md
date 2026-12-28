# Anonimizza dati – plugin gratuito di PIC AI per Claude

Prima di incollare una mail, un preventivo o un documento in ChatGPT o Claude, togli i dati personali. Questo plugin lo fa per te, **sul tuo computer**, e ti lascia una tabella per rimetterli dopo.

Creato da Amir Piccardo, DPO e sviluppatore di [PIC AI](https://opicai.it).

## Cosa toglie
Email, codici fiscali, partite IVA, IBAN, carte di pagamento, telefoni italiani, date di nascita, indirizzi, targhe, numeri di documenti. I **nomi di persona** li riconosce Claude leggendo il testo, perché con regole fisse si sbaglia troppo.

## Esempio
Prima:
> Gentile Mario Rossi, confermo l'appuntamento in via Roma 12. Il suo codice fiscale RSSMRA80A01H501U e l'IBAN IT60X0542811101000000123456 sono registrati. Per info 347 123 4567 o mario.rossi@email.it

Dopo:
> Gentile [PERSONA_1], confermo l'appuntamento in [INDIRIZZO_1]. Il suo codice fiscale [CF_1] e l'IBAN [IBAN_1] sono registrati. Per info [TELEFONO_1] o [EMAIL_1]

## Installazione (Claude Code)
```
/plugin marketplace add amirpiccardo/plugin-opicai
/plugin install anonimizza-dati@plugin-opicai
```
Poi chiedi: *"anonimizza questo testo"*.


Senza Claude, puoi usare direttamente lo script (serve solo Python 3.10 o successivo):
```
python scripts/anonimizza.py mio_testo.txt --mappa --nomi "Mario Rossi"
```

## Limiti
È una pseudonimizzazione: riduce molto il rischio, ma controlla sempre il risultato. Per dati sanitari, giudiziari o di minori non usare chatbot pubblici, oppure usa una versione aziendale con accordo sul trattamento dei dati (DPA).

Licenza MIT.
