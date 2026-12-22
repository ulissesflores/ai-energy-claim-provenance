<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="Nei registri di MLPerf Inference: Datacenter, 0 delle 170 righe di risultato NVIDIA riportano l'indicatore di potenza; Lenovo ne ha 12 su B200." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/prose-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18564/badge)](https://www.bestpractices.dev/projects/18564)

`0.2.0` · pre-rilascio, ancora senza DOI · [github.com/ulissesflores/ai-energy-claim-provenance](https://github.com/ulissesflores/ai-energy-claim-provenance)

</div>

> [!IMPORTANT]
> **Risultato.** Nei registri congelati di MLPerf Inference: Datacenter dei round v5.0, v5.1 e v6.0,
> **170 righe di risultato** hanno NVIDIA come sottomettitore e **nessuna** riporta l'indicatore di
> potenza del registro (`has_power`). Nella v5.1 Lenovo ha **12 righe con quell'indicatore su B200**.
> Questi conteggi descrivono ciò che i registri hanno pubblicato; non dicono se siano state fatte
> altre misure di potenza, né perché una riga abbia o non abbia l'indicatore. Le directory di sistema
> `_MaxQ` esistono negli elenchi della v4.0 (H100) e della v4.1 (H200) e in nessuno dei tre round
> successivi; quella della v4.1 contiene le sottocartelle `power/` e `ranging/`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0 di 170 righe di risultato datacenter NVIDIA con l'indicatore di potenza; 12 righe di risultato Lenovo con l'indicatore di potenza su B200 nella v5.1; 179x di energia del pashto meridionale rispetto all'inglese, come stampato nella Tabella 1; 99,04% dell'elettricità di Microsoft in America Latina non è in nessuna sede elencata nella Tabella 15." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

## L'articolo

**Portoghese (pt-BR):** *O Brasil virou destino de data center e não mede o que eles gastam*,
pubblicato il 2026-09-04 su [ulissesflores.com/energia](https://ulissesflores.com/energia).

È pubblicato anche in inglese, spagnolo, italiano ed ebraico:
[/energia-en](https://ulissesflores.com/energia-en) ·
[/energia-es](https://ulissesflores.com/energia-es) ·
[/energia-it](https://ulissesflores.com/energia-it) ·
[/energia-he](https://ulissesflores.com/energia-he).

> [!NOTE]
> Questo repository è stato pubblicato prima dell'articolo di proposito: l'ultimo paragrafo
> dell'articolo rimanda qui, quindi l'indirizzo doveva esistere prima che il testo potesse citarlo.

Questo repository è il compagno di quell'articolo. Ogni cifra che l'articolo calcola da sé è qui come
codice, con un test che blocca il valore pubblicato. Un valore è trascritto invece di essere
ricalcolato, i 179x della Tabella 1 del preprint di Deng et al., e la tabella qui sotto dice quale.

## Cosa offre

1. **Cinque insiemi di cifre ricalcolati da fonti primarie**, ciascuno una cifra che l'articolo
   deriva invece di ripetere: il divario di energia tra 122 lingue, la serie di cinque aste di
   capacità di PJM, la variazione del prezzo residenziale dell'elettricità negli USA, l'elettricità
   dei datacenter di Microsoft per sede rispetto al totale regionale e il conteggio delle righe di
   risultato NVIDIA con l'indicatore di potenza nei registri di MLPerf Inference: Datacenter.
2. **Una tabella da affermazione ad asserzione.** `tests/test_article_numbers.py` ha 31 righe, una per
   frase o etichetta di figura pubblicata, che collega il testo dell'articolo al valore che questo
   codice deriva. Se i due divergono, la suite diventa rossa. Non conserva il testo dell'articolo: una
   modifica successiva dell'articolo non viene rilevata.
3. **Provenienza nei due sensi.** Una catena SHA-256 sigilla codice, test, evidenza congelata e
   risultati derivati; e `fetch_sources.py` torna agli editori, riscarica le undici fonti e
   ri-deriva parte dell'evidenza congelata dai documenti (l'elenco è in
   [Integrità](#integrità)).

## In sintesi

| Insieme | Cifra principale | Fonte primaria | Cosa è conservato qui |
|---|---|---|---|
| Divario di energia tra lingue | 179x tra inglese e pashto meridionale (Tabella 1, trascritto; la Tabella 5 dà 187,8x per la stessa coppia) | Deng et al., arXiv:2606.21869v1 | cinque righe della Tabella 5 e il rapporto della Tabella 1; il dataset che accompagna lo studio (CC BY-NC-SA) è assente |
| Aste di capacità PJM | 28,92 -> 269,92 -> 329,17 -> 333,44 -> 325,00 USD/MW-giorno | Rapporti delle Base Residual Auction PJM | cinque prezzi e una breve frase di ancoraggio per rapporto |
| Prezzo residenziale USA | +31,7% dalla media del 2020 a quella del 2025 | EIA API v2, `electricity/retail-sales` | la serie come servita (pubblico dominio) |
| Microsoft per sede | 655.194 MWh, 99,04% del totale America Latina, fuori da ogni sede della Tabella 15 | Microsoft 2026 Environmental Data Fact Sheet | le 29 righe trascritte della Tabella 15 e tre totali della Tabella 13 |
| Indicatore di potenza MLPerf | 170 righe di risultato NVIDIA, 0 con l'indicatore | MLCommons `summary_results.json` (v5.0, v5.1, v6.0) | una proiezione filtrata di 1.971 righe (Apache-2.0) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python make_provenance.py --verify
python run_all.py
```

Prima `--verify`: confronta i file versionati con il sigillo versionato. `run_all.py` ripete quel controllo e si ferma, senza scrivere nulla, se un file sigillato è cambiato; rifiuta anche risultati derivati che differiscano dall'`output/results.json` versionato. Una versione nuova che cambia l'evidenza esegue `python run_all.py --reseal`, che riscrive `output/results.json`, esegue i test e **risigilla** la catena. Il flusso di CI verifica prima e fallisce davanti a qualsiasi cambio in `output/`.

Output atteso:

```text
provenance verified: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f (29 files)
results written: .../output/results.json (5 conjuntos)
107 passed
provenance written: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Registrazione del terminale: make_provenance.py --verify stampa il sigillo verificato e run_all.py termina con i test superati e il sigillo scritto." src="assets/demo/verify-light.gif" width="100%">
</picture>

Per tornare agli editori invece di fidarsi di `data/` servono accesso alla rete e `pdftotext`
(Poppler). I download vanno in una cartella temporanea cancellata al termine dell'esecuzione; `--keep` li mette in `sources/`, sostituendo i file con lo stesso nome e senza rimuovere altro:

```bash
python fetch_sources.py
```

## Risultati

| # | Pubblicato nell'articolo | Derivato qui | Tipo |
|---|---|---|---|
| 1 | 122 lingue misurate | `n_languages = 122` | trascritto |
| 2 | 179x tra inglese e pashto meridionale (Tabella 1) | `table_1_english_pashto_ratio = 179.0` | trascritto |
| 3 | 187,8x per la stessa coppia (Tabella 5, ciò che disegna la figura) | `table_5_english_pashto_ratio = 187.81` | ricalcolato |
| 4 | Il portoghese è la seconda più economica delle 122, con 1,47x l'inglese | `rank = 2`, `ratio = 1.4667` | rapporto ricalcolato, posizione congelata |
| 5 | Shan: 175x l'energia, 10,6% di accuratezza contro il 94,6% dell'inglese | `ratio = 175.41`, `accuracy = 10.6` | rapporto ricalcolato |
| 6 | La serie PJM su cinque anni di consegna | `[28.92, 269.92, 329.17, 333.44, 325.00]` | trascritto |
| 7 | Il salto dalla prima asta alla seconda | `+833.3%` | ricalcolato |
| 8 | Il prezzo residenziale negli USA, dal 2020 al 2025 | `13.16 -> 17.33 cents/kWh`, `+31.7%` | ricalcolato |
| 9 | Lo stesso, da novembre 2022 a giugno 2026 (due mesi singoli) | `15.55 -> 18.34 cents/kWh`, `+17.9%` | ricalcolato |
| 10 | 29 sedi Microsoft per 15.931.489 MWh, 43% del consumo totale dell'azienda | `located_sum = 15931489`, `share = 43.03%` | ricalcolato |
| 11 | 661.556 meno 6.362 fa 655.194 MWh, 99,04% del consumo regionale | `unlocated = 655194`, `99.04%` | ricalcolato |
| 12 | NVIDIA: 75 + 34 + 61 = 170 righe di risultato datacenter, 0 con l'indicatore di potenza | `170`, `0` | contato |
| 13 | Lenovo: 12 righe con l'indicatore di potenza su B200, v5.1 | `12`, `NVIDIA B200-SXM-180GB` | contato |
| 14 | v6.0: nessuna riga datacenter con l'indicatore, 0 su 465 | `0`, `465` | contato |
| 15 | `_MaxQ` solo nella v4.0 e nella v4.1 | `v4.0: 1`, `v4.1: 1`, `v5.0/v5.1/v6.0: 0` | contato |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Prezzo di chiusura dell'asta di capacità PJM in USD per MW-giorno: 28,92; 269,92; 329,17; 333,44 e 325,00 per gli anni di consegna dal 2024/2025 al 2028/2029." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

Il ragionamento sezione per sezione, compreso ciò che servirebbe a spostare ogni cifra, è in
[`docs/findings.md`](docs/findings.md) (in inglese).

## Cosa si afferma e cosa no

**Si afferma.** Che i valori qui sopra sono ciò che contengono i documenti citati, come ottenuti nelle
date registrate in `data/SOURCES.json`, e che l'aritmetica che li trasforma nelle frasi
dell'articolo è quella di `code/`.

**Non si afferma.**

- Nulla sull'intenzione né su ciò che è stato misurato. Una riga non ha l'indicatore di potenza se
  nessun risultato di potenza è stato sottoposto, accettato o pubblicato con essa; il registro non
  dice quale dei casi. La proiezione conserva un booleano, non i valori di potenza, e rifiuta una riga il cui indicatore manchi o non sia booleano.
- Le 1.971 righe congelate sono 1.971 righe di risultato, ciascuna distinta da ID di sottomissione, modello e scenario; le
  170 righe NVIDIA appartengono a 21 ID di sottomissione e le 12 di Lenovo a due. Dodici righe della
  v5.0 sono etichettate `datacenter,edge` e restano fuori dal conteggio esatto dei datacenter.
- `_MaxQ` è un nome di directory sotto `closed/NVIDIA/results`; un altro nome potrebbe nascondere
  un'esecuzione con misura di potenza. Solo la directory H200 della v4.1 ha le sottocartelle `power/` e
  `ranging/` congelate.
- Microsoft: la Tabella 15 copre datacenter di proprietà sotto controllo operativo e lascia fuori le
  sedi sotto l'1% del totale; la Tabella 13 è un totale regionale più ampio. I 655.194 MWh sono ciò
  che le sedi della Tabella 15 non spiegano, non la prova che nessuna sede sia stata pubblicata
  altrove. Il documento non dice perché il Brasile manchi.
- PJM: i rapporti 2026/2027 e 2027/2028 affermano che i prezzi hanno chiuso al tetto; il testo
  2028/2029 congelato qui dice che tutte e quattro le zone hanno chiuso a 325,00 USD e non nomina il
  tetto. Il test verifica quali sono le tre aste contrassegnate; non le confronta con un tetto pubblicato.
- I rapporti tra lingue vengono da un modello (Qwen3-8B), un benchmark (Belebele) e una GPU; nulla
  qui verifica che valgano per altri modelli o hardware, e i valori assoluti non possono essere
  estrapolati direttamente ai sistemi di produzione. Il preprint non è ancora stato valutato da revisori indipendenti.
- EIA: "17,9%" confronta due mesi singoli (novembre 2022 e giugno 2026), non medie annuali.
- I benchmark fuori da MLPerf Inference: Datacenter (Green500, SPECpower, altre suite MLPerf) non
  sono stati esaminati.

**Congelato.** `data/` è ciò che gli editori hanno detto in una data, non un flusso in tempo reale. Un
rapporto spostato rende rossa la Track 2; un cambio inatteso di digest fa fallire l'esecuzione, mentre una fonte marcata come variabile per natura (la serie EIA) viene solo segnalata. Il dataset che accompagna lo studio di Deng et al. e il testo dell'articolo sono assenti di proposito,
quindi l'ordine "seconda più economica su 122" si verifica solo nella Track 2; vedi
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integrità

```text
chain_hash = 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

Una catena SHA-256 su 29 file: i tre punti di ingresso, `code/`, `tests/`, `data/` e
`output/results.json`. Ricalcola e confronta:

```bash
python make_provenance.py --verify
```

Il sigillo mostra che questi file sono quelli versionati; non autentica chi li ha scritti, quando una
fonte è stata letta né che un valore sia corretto. Gli anelli per file sono in
[`output/hash-chain.md`](output/hash-chain.md). Il lockfile, la versione di Python, la documentazione,
i README, `pyproject.toml` e tutto ciò che sta in `assets/` restano fuori dalla catena, così il
sigillo sopravvive al cambio di macchina.

La Track 2 (`fetch_sources.py`) ri-deriva le righe del registro MLPerf, i nomi dei sistemi NVIDIA, le
righe e le posizioni della Tabella 5 di Deng, le righe della Tabella 15 di Microsoft, i prezzi PJM e
la serie EIA. **Non** ricontrolla il rapporto della Tabella 1 di Deng, i totali della Tabella 13 di
Microsoft, gli indicatori di tetto PJM né le directory `power/` e `ranging/`, e la sua ultima
riga li elenca.

## Struttura

```text
run_all.py             offline: results -> tests -> provenance seal
make_provenance.py     builds and --verify's the SHA-256 chain
fetch_sources.py       Track 2: re-download the primaries and re-derive data/
code/                  one module per set, plus the raw-source parsers
data/                  frozen evidence + SOURCES.json (URL, licence, digest)
tests/                 published numbers, the claim table, determinism
assets/brand/          banner, cards and chart in five languages, drawn from the results
assets/demo/           terminal recordings of the seal check
output/                results.json, provenance.json, hash-chain.md
docs/findings.md       what each number means and what would move it
docs/adr/              decisions, including what the seal covers
```

## Crediti

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f2937.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-005580.svg)](http://lattes.cnpq.br/6905246706890561)

## Citazione

Ancora senza DOI: questo repository è in pre-rilascio alla versione `0.2.0`, e il primo rilascio
GitHub sarà quello che lo genera. Fino ad allora, cita il commit che hai eseguito
(`git rev-parse HEAD`).

```bibtex
@software{flores_ai_energy_claim_provenance_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {ai-energy-claim-provenance: recomputation and provenance for the
             self-calculated figures in "O Brasil virou destino de data center
             e não mede o que eles gastam"},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/ai-energy-claim-provenance}
}
```

Quando il DOI esisterà, preferisci il **DOI del concetto** per citare il progetto nel suo insieme (rimanda
sempre alla versione più recente) e il **DOI della versione** per citare lo stato esatto che hai
eseguito. I metadati leggibili dalle macchine sono in [`CITATION.cff`](CITATION.cff),
[`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json).

## Licenza

Il codice è [Apache-2.0](LICENSES/Apache-2.0.txt); testo e documentazione sono
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). I termini di terzi, e ciò che viene o non viene ridistribuito da
ciascuna fonte, sono nel [`NOTICE`](NOTICE); i dati di altri editori restano sotto i loro termini.

## Riferimenti

- Deng et al., *The Language-Energy Divide*, [arXiv:2606.21869v1](https://arxiv.org/abs/2606.21869) (preprint)
- MLCommons, [MLPerf Inference: Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)
- Microsoft, [2026 Environmental Data Fact Sheet](https://aka.ms/SustainabilityFactsheet2026)
- PJM Interconnection, [Base Residual Auction reports](https://www.pjm.com/markets-and-operations/rpm)
- U.S. Energy Information Administration, [Open Data API](https://www.eia.gov/opendata/)
- Lawrence Berkeley National Laboratory, *2025 United States Data Center Energy Usage Report*, [DOI 10.71468/P1RP4F](https://doi.org/10.71468/P1RP4F)
