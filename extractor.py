"""Neural Vault — motore di estrazione strutturata locale (regole + Ollama opzionale).

Principio: l'estrazione propone, una persona valida. Ogni record nasce
"da controllare" e porta con sé `review_reasons`: i motivi concreti per cui
va guardato (scadenza mancante, controparte non trovata, importo ambiguo...).
Nessun dato lascia il computer: Ollama, se usato, è solo su localhost.
"""
import hashlib
import json
import os
import re
import urllib.request
from datetime import date

CATEGORIES = {
    "Fatture": ["fattura", "invoice", "iva", "totale da pagare", "scadenza pagamento"],
    "Contratti": ["contratto", "accordo", "rinnovo", "clausola", "recesso"],
    "Legale": ["diffida", "tribunale", "avvocato", "citazione", "decreto ingiuntivo"],
    "Marketing": ["campagna", "preventivo marketing", "social media", "advertising"],
    "Bollette": ["bolletta", "energia elettrica", "consumo", "fornitura gas", "fornitura acqua"],
    "Assicurazioni": ["polizza", "assicurazione", "premio annuale", "copertura"],
}

MONTHS = {"gennaio": 1, "febbraio": 2, "marzo": 3, "aprile": 4, "maggio": 5,
          "giugno": 6, "luglio": 7, "agosto": 8, "settembre": 9, "ottobre": 10,
          "novembre": 11, "dicembre": 12}

_DATE_RE = re.compile(
    r"\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b"
    r"|\b(\d{1,2})\s+(" + "|".join(MONTHS) + r")\s+(\d{4})\b", re.I)

DEADLINE_LABELS = ("scadenza", "scade", "entro il", "pagamento entro",
                   "data di scadenza", "termine ultimo")
DOCDATE_LABELS = ("data documento", "data emissione", "emessa il", "emesso il",
                  "decorrenza", "data:")


def _to_iso(m):
    try:
        if m.group(1):
            return date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
        return date(int(m.group(6)), MONTHS[m.group(5).lower()], int(m.group(4))).isoformat()
    except ValueError:
        return None


def _labelled_dates(text, labels):
    out = []
    low = text.lower()
    for label in labels:
        for m in re.finditer(re.escape(label), low):
            dm = _DATE_RE.search(text[m.end():m.end() + 40])
            if dm and _to_iso(dm):
                out.append(_to_iso(dm))
    return out


def parse_dates(text):
    return sorted({iso for m in _DATE_RE.finditer(text) if (iso := _to_iso(m))})


def parse_document_dates(text):
    """(data_documento, scadenza): prima le etichette, poi le date libere.
    Corregge il difetto precedente: una sola data 'scadenza' finiva in
    document_date e la scadenza restava vuota."""
    deadline_hits = _labelled_dates(text, DEADLINE_LABELS)
    doc_hits = _labelled_dates(text, DOCDATE_LABELS)
    all_dates = parse_dates(text)
    deadline = deadline_hits[-1] if deadline_hits else ""
    document_date = doc_hits[0] if doc_hits else ""
    rest = [d for d in all_dates if d != deadline and d != document_date]
    if not document_date and rest:
        document_date = rest[0]
        rest = rest[1:]
    if not deadline and rest:
        deadline = rest[-1]
    if deadline and document_date == deadline and len(all_dates) == 1 and deadline_hits:
        document_date = ""
    return document_date, deadline


_AMOUNT_RE = re.compile(
    r"(?:€|EUR|euro)\s*(\d{1,3}(?:\.\d{3})+(?:,\d{2})?|\d+,\d{2}|\d+\.\d{2}|\d+)"
    r"|(\d{1,3}(?:\.\d{3})+(?:,\d{2})?|\d+,\d{2})\s*(?:€|EUR|euro)", re.I)


def _amount_value(raw):
    raw = raw.strip()
    if "," in raw:
        return float(raw.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", raw):
        return float(raw.replace(".", ""))
    return float(raw)


def _all_amounts(text):
    out = []
    for m in _AMOUNT_RE.finditer(text):
        try:
            out.append((m.start(), round(_amount_value(m.group(1) or m.group(2)), 2)))
        except ValueError:
            pass
    return out


def parse_amount(text):
    """Preferisce l'importo vicino a 'totale da pagare'/'totale', altrimenti
    il primo. Prima prendeva sempre il primo (spesso l'imponibile)."""
    amounts = _all_amounts(text)
    if not amounts:
        return None
    low = text.lower()
    for label in ("totale da pagare", "importo totale", "totale fattura", "totale"):
        for m in re.finditer(re.escape(label), low):
            near = [a for pos, a in amounts if m.end() - 5 <= pos <= m.end() + 40]
            if near:
                return near[0]
    return amounts[0][1]


def categorize(text):
    low = text.lower()
    best, score = "Altro", 0
    for cat, keys in CATEGORIES.items():
        s = sum(len(re.findall(r"(?<!\w)" + re.escape(k) + r"(?!\w)", low)) for k in keys)
        if s > score:
            best, score = cat, s
    return best


def counterparty(text):
    m = re.search(r"(?i:fornitore|controparte|emessa da|intestata a|società)[:\s]+"
                  r"([A-Z][\w&.' -]{2,40}?(?:S\.r\.l\.|S\.p\.A\.)?)(?:\n|,|;|$)", text)
    if m:
        return m.group(1).strip(" .-")
    m = re.search(r"\b([A-Z][\w&.'-]{2,}(?:\s+[A-Z][\w&.'-]{2,}){0,3}\s+"
                  r"(?:S\.r\.l\.|S\.p\.A\.|Ltd|GmbH))\b", text)
    return m.group(1).strip() if m else ""


def summarize(text, limit=220):
    clean = re.sub(r"\s+", " ", text).strip()
    return clean[:limit] + ("…" if len(clean) > limit else "")


def fingerprint(text):
    norm = re.sub(r"\s+", " ", text.lower()).strip()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def ollama_summary(text, model=None, timeout=10):
    """Ollama solo su localhost. Modello da NV_OLLAMA_MODEL, default
    qwen3:14b (quello installato da Ale; prima era qwen3:8b, assente)."""
    model = model or os.environ.get("NV_OLLAMA_MODEL", "qwen3:14b")
    try:
        req = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=json.dumps({"model": model, "stream": False,
                             "prompt": "Riassumi in italiano in 2 frasi, con scadenza e "
                                       "importo se presenti:\n" + text[:4000]}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read()).get("response", "").strip() or None
    except Exception:
        return None


def extract(text, title="", use_ollama=False):
    document_date, deadline = parse_document_dates(text)
    amount = parse_amount(text)
    cp = counterparty(text)
    category = categorize(text)
    reasons = []
    if not deadline:
        reasons.append("scadenza non trovata")
    if not cp:
        reasons.append("controparte non trovata")
    if amount is None:
        reasons.append("importo non trovato")
    if category == "Altro":
        reasons.append("categoria incerta")
    if len(_all_amounts(text)) > 1 and "totale" not in text.lower():
        reasons.append("più importi presenti, verificare quale conta")
    ollama = ollama_summary(text) if use_ollama else None
    return {
        "title": title or (text.strip().splitlines()[0][:80] if text.strip()
                           else "Documento senza titolo"),
        "category": category,
        "counterparty": cp,
        "document_date": document_date,
        "deadline": deadline,
        "amount_eur": amount,
        "status": "da controllare",
        "summary": ollama or summarize(text),
        "engine": "ollama-locale" if ollama else "regole-demo",
        "fingerprint": fingerprint(text),
        "review_reasons": reasons,
    }


if __name__ == "__main__":
    import sys
    print(json.dumps(extract(sys.stdin.read()), ensure_ascii=False, indent=2))
