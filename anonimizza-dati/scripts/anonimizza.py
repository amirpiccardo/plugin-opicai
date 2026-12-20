#!/usr/bin/env python3
"""Toglie i dati personali più comuni da un testo italiano prima di incollarlo in un chatbot.

Uso:
    python anonimizza.py file.txt            -> stampa il testo anonimizzato
    python anonimizza.py file.txt --mappa    -> stampa anche la tabella segnaposto -> valore originale (resta solo sul tuo computer)
    type file.txt | python anonimizza.py     -> legge dallo standard input

Riconosce: email, codici fiscali, partite IVA, IBAN, carte di pagamento, numeri di telefono italiani,
date di nascita scritte vicino a "nato/a", indirizzi (via, piazza, corso...), targhe, numeri di documenti.
Richiede Python 3.10 o successivo.
I NOMI DI PERSONA non si riconoscono in modo affidabile con regole fisse: li gestisce Claude (vedi SKILL.md)
oppure li passi tu con --nomi "Mario Rossi,Anna Bianchi".
Nessun dato lascia il computer: lo script non usa internet.
"""
import argparse
import re
import sys

# Ordine importante: prima i formati più specifici.
REGOLE = [
    ("EMAIL", r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]){11,30}\b"),
    # Codice fiscale, anche con omocodia (cifre sostituite dalle lettere L M N P Q R S T U V).
    ("CF", r"\b[A-Z]{6}[\dLMNPQRSTUV]{2}[A-EHLMPR-T][\dLMNPQRSTUV]{2}[A-Z][\dLMNPQRSTUV]{3}[A-Z]\b"),
    ("CARTA", r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
    ("PIVA", r"\b(?:P\.?\s?IVA|partita iva)[:\s]*(?:IT)?\d{11}\b|\bIT\d{11}\b"),
    ("TELEFONO", r"(?<![\w+])(?:\+39[\s.-]?)?(?:3\d{2}|0\d{1,3})[\s.-]?\d{3,4}[\s.-]?\d{3,4}\b"),
    ("DATA_NASCITA", r"\b(?:nat[oa]|data di nascita)\b[^\n\d]{0,15}\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}"),
    ("INDIRIZZO", r"\b(?i:via|viale|piazza|piazzale|corso|largo|vicolo|strada|località|loc\.)\s+(?:(?:dei|degli|delle|del|della|di|de|d')\s*)?[A-ZÀ-Ü][\w'àèéìòù]*(?:\s+(?:(?:dei|degli|delle|del|della|di|de)\s+)?[A-ZÀ-Ü][\w'àèéìòù]*){0,3}(?:,?\s*\d+[a-zA-Z]?\b)?"),
    ("PIVA_SOLA", r"(?<![\d.,])\b\d{11}\b(?![.,]\d)"),
    ("TARGA", r"\b[A-Z]{2}\s?\d{3}\s?[A-Z]{2}\b"),
    ("DOCUMENTO", r"\b(?:CA\d{5}[A-Z]{2}|[A-Z]{2}\d{7})\b"),
]


def anonimizza(testo: str, nomi: list[str] | None = None):
    mappa: dict[str, str] = {}
    contatori: dict[str, int] = {}

    def segnaposto(tipo: str, valore: str) -> str:
        for k, v in mappa.items():
            if v == valore:
                return k
        contatori[tipo] = contatori.get(tipo, 0) + 1
        chiave = f"[{tipo}_{contatori[tipo]}]"
        mappa[chiave] = valore
        return chiave

    for nome in sorted({n.strip() for n in (nomi or []) if n.strip()}, key=len, reverse=True):
        testo = re.sub(r"\b" + re.escape(nome) + r"\b", lambda m: segnaposto("PERSONA", m.group(0)), testo, flags=re.IGNORECASE)

    for tipo, regola in REGOLE:
        flags = re.IGNORECASE if tipo in ("EMAIL", "PIVA", "DATA_NASCITA", "CF", "IBAN") else 0
        testo = re.sub(regola, lambda m, t=tipo: segnaposto(t, m.group(0)), testo, flags=flags)
    return testo, mappa


def main():
    p = argparse.ArgumentParser(description="Anonimizza un testo prima di usarlo in un chatbot.")
    p.add_argument("file", nargs="?", help="file di testo (se manca legge dallo standard input)")
    p.add_argument("--nomi", default="", help="nomi di persona da sostituire, separati da virgola")
    p.add_argument("--mappa", action="store_true", help="stampa anche la tabella per rimettere i dati")
    a = p.parse_args()
    testo = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    risultato, mappa = anonimizza(testo, a.nomi.split(","))
    sys.stdout.reconfigure(encoding="utf-8")
    print(risultato)
    if a.mappa and mappa:
        print("\n--- MAPPA (non incollarla nel chatbot) ---")
        for k, v in mappa.items():
            print(f"{k} = {v}")


if __name__ == "__main__":
    main()
