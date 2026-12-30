import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from extractor import extract, parse_amount, parse_dates, categorize, fingerprint

def test_invoice():
    r = extract("Fattura n. 42\nFornitore: AlphaCorp S.r.l.\nData 01/12/2026\nScadenza pagamento 31/12/2026\nTotale da pagare € 1.250,50 IVA inclusa")
    assert r["category"] == "Fatture", r
    assert r["amount_eur"] == 1250.50, r
    assert r["document_date"] == "2026-12-01" and r["deadline"] == "2026-12-31", r
    assert "AlphaCorp" in r["counterparty"], r
    assert r["status"] == "da controllare" and r["review_reasons"] == [], r

def test_contract_italian_date():
    r = extract("Contratto di servizio con rinnovo automatico. Decorrenza 1 gennaio 2027, scadenza 31 dicembre 2027. Canone euro 18.500,00")
    assert r["category"] == "Contratti" and r["deadline"] == "2027-12-31" and r["amount_eur"] == 18500.00, r

def test_amount_and_dates():
    assert parse_amount("importo EUR 99,90") == 99.90
    assert parse_dates("dal 02/01/2026 al 15/02/2026") == ["2026-01-02", "2026-02-15"]
    assert categorize("polizza assicurazione premio annuale") == "Assicurazioni"

def test_single_deadline_date_not_lost():
    # Regressione 30/12/2026: prima la scadenza singola finiva in document_date.
    r = extract("Scadenza pagamento 31/12/2026. Fattura totale da pagare euro 100,00")
    assert r["deadline"] == "2026-12-31" and r["document_date"] == "", r

def test_total_beats_taxable_base():
    # Regressione: prima prendeva l'imponibile (primo importo), non il totale.
    r = extract("Fattura imponibile € 1.000,00 IVA € 220,00 totale da pagare € 1.220,00 data 01/12/2026 scadenza 31/12/2026")
    assert r["amount_eur"] == 1220.00, r

def test_thousands_without_decimals():
    # Regressione: "€ 1.250" veniva letto 1.25.
    assert parse_amount("canone € 1.250") == 1250.0
    assert parse_amount("EUR 99.90") == 99.90

def test_invalid_date_rejected():
    assert parse_dates("scadenza 31/02/2026") == []

def test_review_reasons_declared_not_invented():
    r = extract("Appunto generico senza dati utili")
    assert r["deadline"] == "" and r["amount_eur"] is None and r["counterparty"] == ""
    assert "scadenza non trovata" in r["review_reasons"]
    assert "categoria incerta" in r["review_reasons"]

def test_fingerprint_duplicate():
    assert fingerprint("Fattura  X\n totale") == fingerprint("fattura x totale")
    assert fingerprint("a") != fingerprint("b")

if __name__ == "__main__":
    test_invoice(); test_contract_italian_date(); test_amount_and_dates()
    test_single_deadline_date_not_lost(); test_total_beats_taxable_base()
    test_thousands_without_decimals(); test_invalid_date_rejected()
    test_review_reasons_declared_not_invented(); test_fingerprint_duplicate()
    print("OK 9 test extractor")
