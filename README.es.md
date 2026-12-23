<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="En los registros de MLPerf Inference: Datacenter, 31 de 1.956 filas de resultado traen el indicador de potencia; NVIDIA, 0 de 170." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/prose-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-results_table_checked-informational.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18564/badge)](https://www.bestpractices.dev/projects/18564)

`0.2.0` · versión previa, aún sin DOI · [github.com/ulissesflores/ai-energy-claim-provenance](https://github.com/ulissesflores/ai-energy-claim-provenance)

</div>

> [!IMPORTANT]
> **Hallazgo.** En los registros congelados de MLPerf Inference: Datacenter de las rondas v5.0, v5.1 y
> v6.0, **31 de 1.956 filas de resultado** traen el indicador de potencia del registro (`has_power`).
> Son de dos nombres del campo `submitter`, Fujitsu y Lenovo. NVIDIA tiene **170 filas, ninguna con el
> indicador**. En las dos rondas anteriores, sus listados tienen un directorio de sistema `_MaxQ` cada
> uno (H100 en la v4.0, H200 en la v4.1); en estas tres, ninguno. Es un nombre de directorio, y solo el
> de la v4.1 tiene aquí congeladas las subcarpetas `power/` y `ranging/`. Los recuentos dicen qué se
> publicó, no qué más se midió ni por qué.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="31 de 1.956 filas de resultado de datacenter con el indicador de potencia; 0 de 170 filas de NVIDIA con el indicador; 179x de energía del pastún del sur frente al inglés, como se imprime en la Tabla 1; 99,04% del total de Microsoft en América Latina no explicado por las ubicaciones de la Tabla 15." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

## El artículo

**Portugués (pt-BR):** *O Brasil virou destino de data center e não mede o que eles gastam*,
publicado el 2026-09-04 en [ulissesflores.com/energia](https://ulissesflores.com/energia).

También está publicado en inglés, español, italiano y hebreo:
[/energia-en](https://ulissesflores.com/energia-en) ·
[/energia-es](https://ulissesflores.com/energia-es) ·
[/energia-it](https://ulissesflores.com/energia-it) ·
[/energia-he](https://ulissesflores.com/energia-he).

Este repositorio es el acompañante de ese artículo. El código de los cálculos propios del artículo está aquí. La tabla de resultados dice qué valores se
transcriben, se recalculan o se cuentan, y una prueba compara sus números con los derivados, en los
cinco idiomas.

## Qué aporta

1. **Cinco conjuntos de cifras recalculados a partir de fuentes primarias**, cada uno una cifra que
   el artículo deriva en lugar de repetir: la brecha de energía entre 122 idiomas, la serie de cinco
   subastas de capacidad de PJM, la variación del precio residencial de la electricidad en EE. UU., la
   electricidad de los datacenters de Microsoft por ubicación frente al total regional y el recuento
   de filas de resultado de NVIDIA con el indicador de potencia en los registros de MLPerf Inference:
   Datacenter.
2. **Una tabla de afirmaciones.** `tests/test_article_numbers.py` tiene 31 filas: la frase o rótulo de
   figura publicado, el valor esperado y el valor que este código deriva. La prueba compara los dos
   valores; el texto es una etiqueta y no se comprueba. Una edición posterior del artículo no se detecta.
3. **Procedencia en las dos direcciones.** Una cadena SHA-256 sella código, pruebas, evidencia
   congelada y resultados derivados; y `fetch_sources.py` vuelve a las editoriales, descarga de nuevo
   las once fuentes y re-deriva parte de la evidencia congelada a partir de los documentos (la lista
   está en [Integridad](#integridad)).

## De un vistazo

| Conjunto | Cifra principal | Fuente primaria | Qué se guarda aquí |
|---|---|---|---|
| Brecha de energía entre idiomas | 179x entre inglés y pastún del sur (Tabla 1, transcrito; la Tabla 5 da 187,8x para el mismo par) | Deng et al., arXiv:2606.21869v1 | cinco filas de la Tabla 5 y la razón de la Tabla 1; el conjunto de datos que acompaña al estudio (CC BY-NC-SA) está ausente |
| Subastas de capacidad de PJM | 28,92 -> 269,92 -> 329,17 -> 333,44 -> 325,00 USD/MW-día | Informes de las Base Residual Auctions de PJM | cinco precios y un fragmento ancla por precio |
| Precio residencial en EE. UU. | +31,7% de la media de 2020 a la de 2025 | EIA API v2, `electricity/retail-sales` | la serie tal como se sirve (dominio público) |
| Microsoft por ubicación | 655.194 MWh, 99,04% del total de América Latina, no explicados por las ubicaciones de la Tabla 15 | Microsoft 2026 Environmental Data Fact Sheet | las 29 filas transcritas de la Tabla 15 y tres totales de la Tabla 13 |
| Indicador de potencia de MLPerf | 31 de 1.956 filas de resultado con el indicador; NVIDIA, 0 de 170 | MLCommons `summary_results.json` (v5.0, v5.1, v6.0) | una proyección filtrada de 1.971 filas (Apache-2.0) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python make_provenance.py --verify
python run_all.py
```

Primero `--verify`: compara los archivos con la cadena registrada en `output/provenance.json`. `run_all.py` repite esa comprobación y se detiene antes de reescribir los resultados o el sello si un archivo sellado cambió; también rechaza resultados derivados que difieran del `output/results.json` versionado. Una versión nueva que cambia la evidencia ejecuta `python run_all.py --reseal`, luego pone el sello nuevo en los cinco README, rehace las grabaciones y ejecuta `python run_all.py` otra vez. El flujo de CI verifica primero y falla ante un cambio en los archivos versionados de `output/`.

Salida esperada:

```text
provenance verified: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f (29 files)
results written: .../output/results.json (5 conjuntos)
109 passed
provenance written: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Grabación de terminal: make_provenance.py --verify imprime el sello verificado y run_all.py termina con las pruebas aprobadas y el sello escrito." src="assets/demo/verify-light.gif" width="100%">
</picture>

Para volver a las editoriales en vez de confiar en `data/` hacen falta acceso a la red y `pdftotext`
(Poppler). Las descargas van a una carpeta temporal que se borra al terminar la ejecución; `--keep` las pone en `sources/`, reemplazando archivos del mismo nombre y sin quitar nada más:

```bash
python fetch_sources.py
```

## Resultados

| # | Publicado en el artículo | Derivado aquí | Tipo |
|---|---|---|---|
| 1 | 122 idiomas medidos | `n_languages = 122` | transcrito |
| 2 | 179x entre inglés y pastún del sur (Tabla 1) | `table_1_english_pashto_ratio = 179.0` | transcrito |
| 3 | 187,8x para el mismo par (Tabla 5, lo que dibuja la figura) | `table_5_english_pashto_ratio = 187.81` | recalculado |
| 4 | El portugués es el 2.º más barato de los 122, con 1,47x el inglés | `rank = 2`, `ratio = 1.4667` | razón recalculada, posición congelada |
| 5 | Shan: 175x la energía, 10,6% de acierto frente a 94,6% del inglés | `ratio = 175.41`, `accuracy = 10.6` | razón recalculada |
| 6 | La serie de PJM en cinco años de entrega | `[28.92, 269.92, 329.17, 333.44, 325.00]` | transcrito |
| 7 | El salto de la primera subasta a la segunda | `+833.3%` | recalculado |
| 8 | El precio residencial en EE. UU., 2020 a 2025 | `13.16 -> 17.33 cents/kWh`, `+31.7%` | recalculado |
| 9 | Lo mismo, de noviembre de 2022 a junio de 2026 (dos meses aislados) | `15.55 -> 18.34 cents/kWh`, `+17.9%` | recalculado |
| 10 | 29 ubicaciones de Microsoft que suman 15.931.489 MWh, 43% del consumo total de la empresa | `located_sum = 15931489`, `share = 43.03%` | recalculado |
| 11 | 661.556 menos 6.362 son 655.194 MWh, 99,04% del consumo regional | `unlocated = 655194`, `99.04%` | recalculado |
| 12 | NVIDIA: 75 + 34 + 61 = 170 filas de resultado de datacenter, 0 con el indicador de potencia | `170`, `0` | contado |
| 13 | Lenovo: 12 filas con el indicador de potencia en B200, v5.1 | `12`, `NVIDIA B200-SXM-180GB` | contado |
| 14 | v6.0: ninguna fila de datacenter con el indicador, 0 de 465 | `0`, `465` | contado |
| 15 | `_MaxQ` solo en la v4.0 y la v4.1 | `v4.0: 1`, `v4.1: 1`, `v5.0/v5.1/v6.0: 0` | contado |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Precio de cierre de la subasta de capacidad de PJM en USD por MW-día: 28,92; 269,92; 329,17; 333,44 y 325,00 para los años de entrega de 2024/2025 a 2028/2029." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

Fuera del artículo: sumando todos los nombres del campo `submitter`, el indicador está en 19 de 905 filas
en la v5.0 (Fujitsu), 12 de 586 en la v5.1 (Lenovo) y 0 de 465 en la v6.0, 31 de 1.956 en total. El campo
tiene 40 nombres.

El razonamiento sección por sección, incluido lo que haría falta para mover cada cifra, está en
[`docs/findings.md`](docs/findings.md) (en inglés).

## Qué se afirma y qué no

**Se afirma.** Que los valores de arriba son lo que contienen los documentos citados, tal como se
obtuvieron en las fechas registradas en `data/SOURCES.json`, y que la aritmética que los convierte en
las frases del artículo es la aritmética de `code/`.

**No se afirma.**

- Nada sobre la intención ni sobre lo que se midió. Una fila no tiene el indicador de potencia si no
  se presentó, aceptó o publicó ningún resultado de potencia con ella; el registro no dice cuál de
  los casos. La proyección guarda un booleano, no los valores de potencia, y rechaza una fila cuyo indicador falte o no sea booleano.
- Las 1.971 filas congeladas son 1.971 líneas de resultado, cada una distinguida por ID de envío, modelo y
  escenario; las 170 filas de NVIDIA pertenecen a 21 ID de envío y las 12 de Lenovo a dos. Doce
  filas de la v5.0 están rotuladas `datacenter,edge` y quedan fuera del recuento exacto de
  datacenter.
- `_MaxQ` es un nombre de directorio bajo `closed/NVIDIA/results`; otro nombre podría ocultar una
  ejecución con medición de potencia. Solo el directorio H200 de la v4.1 tiene congeladas las subcarpetas
  `power/` y `ranging/`.
- Microsoft: la Tabla 15 cubre datacenters propios bajo control operativo y deja fuera ubicaciones
  que en conjunto suman menos del 1% del total; la Tabla 13 es un total regional más amplio. Los 655.194 MWh son lo
  que las ubicaciones de la Tabla 15 no explican, no prueba de que no se publicó ninguna ubicación en
  otro lugar. El documento no dice por qué falta Brasil.
- PJM: los informes de 2026/2027 y 2027/2028 afirman que los precios cerraron en el tope; el texto de
  2028/2029 congelado aquí dice que las cuatro zonas cerraron a US$ 325,00 y no nombra el tope. La prueba comprueba cuáles son las tres subastas marcadas; no las compara con un tope publicado.
- Las razones entre idiomas vienen de un modelo (Qwen3-8B), un benchmark (Belebele) y una GPU; aquí
  no se comprueba si se mantienen con otros modelos o equipos, y los valores absolutos no pueden extrapolarse
  directamente a sistemas de producción. El preprint aún no ha sido revisado por pares.
- EIA: "17,9%" compara dos meses aislados (noviembre de 2022 y junio de 2026), no medias anuales.
- Los benchmarks fuera de MLPerf Inference: Datacenter (Green500, SPECpower, otras suites de MLPerf)
  no se examinaron.

**Congelado.** `data/` es lo que las editoriales dijeron en una fecha, no un flujo en vivo. Un informe
movido o un digest inesperado pone la Track 2 en rojo. También un mes de la EIA ausente o un listado de NVIDIA
distinto; un mes que la EIA revisó solo se informa. El conjunto de datos que acompaña al estudio de Deng et al. y el texto del artículo están ausentes a propósito,
así que el orden "segundo más barato de 122" solo se verifica en la Track 2; véase
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integridad

```text
chain_hash = 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

Una cadena SHA-256 sobre 29 archivos: los tres puntos de entrada, `code/`, `tests/`, `data/` y
`output/results.json`. Recalcule y compare:

```bash
python make_provenance.py --verify
```

La comprobación muestra que esos archivos coinciden con la cadena registrada; no autentica quién los escribió, cuándo se
leyó una fuente ni que un valor sea correcto. Los eslabones por archivo están en
[`output/hash-chain.md`](output/hash-chain.md). El lockfile, la versión de Python, la documentación,
los README, el `pyproject.toml` y todo lo que hay en `assets/` quedan fuera de la cadena, para que el
sello sobreviva a un cambio de máquina.

La Track 2 (`fetch_sources.py`) re-deriva las filas del registro de MLPerf, los nombres de sistemas de
NVIDIA, la energía, el acierto y la posición de cinco idiomas de la Tabla 5 de Deng, la electricidad de
cada ubicación de la Tabla 15 de Microsoft, los precios de PJM y la serie de EIA. **No** vuelve a
comprobar la razón de la Tabla 1 de Deng, los totales de la Tabla 13 de Microsoft, el país de cada
ubicación, los indicadores de tope de PJM ni los directorios `power/` y `ranging/`.

## Estructura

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

## Autoría

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f2937.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-005580.svg)](http://lattes.cnpq.br/6905246706890561)

## Cita

Aún sin DOI: `0.2.0` es una versión previa sin DOI; el DOI llegará con un release posterior. Hasta entonces, cite el commit que ejecutó (`git rev-parse HEAD`).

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

Cuando exista el DOI, prefiera el **DOI del concepto** para citar el proyecto en su conjunto (siempre
resuelve a la versión más reciente) y el **DOI de la versión** para citar el estado exacto que
ejecutó. Los metadatos legibles por máquina están en [`CITATION.cff`](CITATION.cff),
[`codemeta.json`](codemeta.json) y [`.zenodo.json`](.zenodo.json).

## Licencia

El código es [Apache-2.0](LICENSES/Apache-2.0.txt); el texto y la documentación son
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). Los términos de terceros, y lo que se redistribuye o no de cada
fuente, están en el [`NOTICE`](NOTICE); los datos de otras editoriales siguen bajo sus términos.

## Referencias

- Deng et al., *The Language-Energy Divide*, [arXiv:2606.21869v1](https://arxiv.org/abs/2606.21869v1) (preprint)
- MLCommons, [MLPerf Inference: Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)
- Microsoft, [2026 Environmental Data Fact Sheet](https://aka.ms/SustainabilityFactsheet2026)
- PJM Interconnection, [Base Residual Auction reports](https://www.pjm.com/markets-and-operations/rpm)
- U.S. Energy Information Administration, [Open Data API](https://www.eia.gov/opendata/)
- Lawrence Berkeley National Laboratory, *2025 United States Data Center Energy Usage Report*, [DOI 10.71468/P1RP4F](https://doi.org/10.71468/P1RP4F)
