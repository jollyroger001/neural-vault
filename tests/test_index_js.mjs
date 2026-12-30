// Verifica le funzioni pure inline in index.html (tra PURE-START/PURE-END)
// senza browser: stessa logica che Ale esegue aprendo la pagina.
import { readFileSync } from "node:fs";
import assert from "node:assert";

const html = readFileSync(new URL("../index.html", import.meta.url), "utf8");
const pure = html.split("/*PURE-START*/")[1].split("/*PURE-END*/")[0];
const api = new Function(pure + ";return {esc,extract,parseAmount,dayDiff,csvCell,fingerprint}")();

// XSS: il testo utente non deve diventare HTML
assert.equal(api.esc('<img src=x onerror="a">'), "&lt;img src=x onerror=&quot;a&quot;&gt;");
// Regressioni estrazione (stesse del motore Python)
let r = api.extract("Scadenza pagamento 31/12/2026. Fattura totale da pagare euro 100,00", "");
assert.equal(r.deadline, "2026-12-31"); assert.equal(r.document_date, "");
r = api.extract("Fattura imponibile € 1.000,00 IVA € 220,00 totale da pagare € 1.220,00", "");
assert.equal(r.amount_eur, 1220);
assert.equal(api.parseAmount("canone € 1.250"), 1250);
r = api.extract("Contratto, decorrenza 1 gennaio 2027, scadenza 31 dicembre 2027", "");
assert.equal(r.deadline, "2027-12-31");
// Scadenza oggi = 0 giorni, non "scaduta" (prima: mezzanotte < ora corrente)
assert.equal(api.dayDiff("2026-12-30", "2026-12-30"), 0);
assert.equal(api.dayDiff("2026-12-29", "2026-12-30"), -1);
// CSV injection neutralizzata
assert.equal(api.csvCell("=SUM(A1)"), "\"'=SUM(A1)\"");
// Duplicati riconoscibili
assert.equal(api.fingerprint("Fattura  X"), api.fingerprint("fattura x"));
// Campi mancanti dichiarati
r = api.extract("appunto senza dati", "");
assert.ok(r.review_reasons.includes("scadenza non trovata"));
console.log("OK 10 assert JS (index.html)");
