<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="Nos registros do MLPerf Inference: Datacenter, 0 das 170 linhas de resultado da NVIDIA trazem o indicador de potência; a Lenovo tem 12 em B200." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/prose-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18564/badge)](https://www.bestpractices.dev/projects/18564)

`0.2.0` · pré-lançamento, ainda sem DOI · [github.com/ulissesflores/ai-energy-claim-provenance](https://github.com/ulissesflores/ai-energy-claim-provenance)

</div>

> [!IMPORTANT]
> **Achado.** Nos registros congelados do MLPerf Inference: Datacenter das rodadas v5.0, v5.1 e v6.0,
> **170 linhas de resultado** têm a NVIDIA como submissora e **nenhuma** traz o indicador de potência
> do registro (`has_power`). Na v5.1 a Lenovo tem **12 linhas com esse indicador em B200**. Essas
> contagens descrevem o que os registros publicaram; não dizem se outras medições de potência foram
> feitas, nem por que uma linha tem ou não o indicador. Os diretórios de sistema `_MaxQ` existem nas
> listagens da v4.0 (H100) e da v4.1 (H200) e em nenhuma das três rodadas seguintes; o da v4.1 tem
> as subpastas `power/` e `ranging/`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="0 de 170 linhas de resultado de datacenter da NVIDIA com o indicador de potência; 12 linhas da Lenovo com o indicador de potência em B200 na v5.1; 179x de energia do pashto do sul contra o inglês, como impresso na Tabela 1; 99,04% da eletricidade da Microsoft na América Latina não está em nenhum local listado na Tabela 15." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

## O artigo

**Português (pt-BR):** *O Brasil virou destino de data center e não mede o que eles gastam*,
publicado em 2026-09-04 em [ulissesflores.com/energia](https://ulissesflores.com/energia).

Também está publicado em inglês, espanhol, italiano e hebraico:
[/energia-en](https://ulissesflores.com/energia-en) ·
[/energia-es](https://ulissesflores.com/energia-es) ·
[/energia-it](https://ulissesflores.com/energia-it) ·
[/energia-he](https://ulissesflores.com/energia-he).

> [!NOTE]
> Este repositório subiu antes do artigo de propósito: o último parágrafo do artigo aponta para cá,
> então o endereço tinha de existir antes de o texto poder citá-lo.

Este repositório é o companheiro desse artigo. Cada número que o artigo calcula por conta própria
está aqui como código, com um teste que trava o valor publicado. Um valor é transcrito em vez de
recalculado, os 179x da Tabela 1 do preprint de Deng et al., e a tabela abaixo diz qual.

## O que este repositório traz

1. **Cinco conjuntos de números recalculados a partir de fontes primárias**, cada um um número que o
   artigo deriva em vez de repetir: a distância de energia entre 122 idiomas, a série de cinco
   leilões de capacidade da PJM, a variação do preço residencial da eletricidade nos EUA, a
   eletricidade dos datacenters da Microsoft por local contra o total regional e a contagem de
   linhas de resultado da NVIDIA com o indicador de potência nos registros do MLPerf Inference:
   Datacenter.
2. **Uma tabela de afirmação para asserção.** `tests/test_article_numbers.py` tem 31 linhas, uma por
   frase ou rótulo de figura publicado, ligando o texto do artigo ao valor que este código deriva.
   Se os dois divergirem, a suíte fica vermelha. Ela não guarda o texto do artigo: uma edição
   posterior do artigo não é detectada.
3. **Proveniência nos dois sentidos.** Uma cadeia SHA-256 sela código, testes, evidência congelada e
   resultados derivados; e `fetch_sources.py` volta às editoras, baixa de novo as onze fontes e
   re-deriva parte da evidência congelada a partir dos documentos (a lista está em
   [Integridade](#integridade)).

## Num relance

| Conjunto | Número-manchete | Fonte primária | O que fica guardado aqui |
|---|---|---|---|
| Distância de energia entre idiomas | 179x entre inglês e pashto do sul (Tabela 1, transcrito; a Tabela 5 dá 187,8x para o mesmo par) | Deng et al., arXiv:2606.21869v1 | cinco linhas da Tabela 5 e a razão da Tabela 1; o conjunto de dados que acompanha o estudo (CC BY-NC-SA) está ausente |
| Leilões de capacidade da PJM | 28,92 -> 269,92 -> 329,17 -> 333,44 -> 325,00 USD/MW-dia | Relatórios dos Base Residual Auctions da PJM | cinco preços e uma frase-âncora curta por relatório |
| Preço residencial nos EUA | +31,7% da média de 2020 para a de 2025 | EIA API v2, `electricity/retail-sales` | a série como servida (domínio público) |
| Microsoft por local | 655.194 MWh, 99,04% do total da América Latina, fora de qualquer local da Tabela 15 | Microsoft 2026 Environmental Data Fact Sheet | as 29 linhas transcritas da Tabela 15 e três totais da Tabela 13 |
| Indicador de potência do MLPerf | 170 linhas de resultado da NVIDIA, 0 com o indicador | MLCommons `summary_results.json` (v5.0, v5.1, v6.0) | uma projeção filtrada de 1.971 linhas (Apache-2.0) |

## Começo rápido

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python make_provenance.py --verify
python run_all.py
```

Primeiro o `--verify`: ele compara os arquivos versionados com o selo versionado. O `run_all.py` repete essa checagem e para, sem gravar nada, se um arquivo selado mudou; também recusa resultados derivados que difiram do `output/results.json` versionado. Uma versão nova que muda a evidência roda `python run_all.py --reseal`, que regrava `output/results.json`, roda os testes e **sela de novo** a cadeia. O fluxo de CI verifica primeiro e falha diante de qualquer mudança em `output/`.

Saída esperada:

```text
provenance verified: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f (29 files)
results written: .../output/results.json (5 conjuntos)
107 passed
provenance written: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Gravação de terminal: make_provenance.py --verify imprime o selo verificado e run_all.py termina com os testes passando e o selo gravado." src="assets/demo/verify-light.gif" width="100%">
</picture>

Para voltar às editoras em vez de confiar em `data/`, são necessários acesso à rede e `pdftotext`
(Poppler). Os downloads vão para uma pasta temporária, apagada ao fim da execução; `--keep` os coloca em `sources/`, substituindo arquivos de mesmo nome e sem remover mais nada:

```bash
python fetch_sources.py
```

## Resultados

| # | Publicado no artigo | Derivado aqui | Tipo |
|---|---|---|---|
| 1 | 122 idiomas medidos | `n_languages = 122` | transcrito |
| 2 | 179x entre inglês e pashto do sul (Tabela 1) | `table_1_english_pashto_ratio = 179.0` | transcrito |
| 3 | 187,8x para o mesmo par (Tabela 5, o que a figura desenha) | `table_5_english_pashto_ratio = 187.81` | recalculado |
| 4 | O português é o 2º mais barato dos 122, com 1,47x o inglês | `rank = 2`, `ratio = 1.4667` | razão recalculada, posição congelada |
| 5 | Shan: 175x a energia, 10,6% de acerto contra 94,6% do inglês | `ratio = 175.41`, `accuracy = 10.6` | razão recalculada |
| 6 | A série da PJM em cinco anos de entrega | `[28.92, 269.92, 329.17, 333.44, 325.00]` | transcrito |
| 7 | O salto do primeiro leilão para o segundo | `+833.3%` | recalculado |
| 8 | O preço residencial nos EUA, 2020 a 2025 | `13.16 -> 17.33 cents/kWh`, `+31.7%` | recalculado |
| 9 | O mesmo, de novembro de 2022 a junho de 2026 (dois meses isolados) | `15.55 -> 18.34 cents/kWh`, `+17.9%` | recalculado |
| 10 | 29 locais da Microsoft somando 15.931.489 MWh, 43% do consumo total da empresa | `located_sum = 15931489`, `share = 43.03%` | recalculado |
| 11 | 661.556 menos 6.362 dá 655.194 MWh, 99,04% do consumo regional | `unlocated = 655194`, `99.04%` | recalculado |
| 12 | NVIDIA: 75 + 34 + 61 = 170 linhas de resultado de datacenter, 0 com o indicador de potência | `170`, `0` | contado |
| 13 | Lenovo: 12 linhas com o indicador de potência em B200, v5.1 | `12`, `NVIDIA B200-SXM-180GB` | contado |
| 14 | v6.0: nenhuma linha de datacenter com o indicador, 0 de 465 | `0`, `465` | contado |
| 15 | `_MaxQ` só na v4.0 e na v4.1 | `v4.0: 1`, `v4.1: 1`, `v5.0/v5.1/v6.0: 0` | contado |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Preço de liquidação do leilão de capacidade da PJM em USD por MW-dia: 28,92; 269,92; 329,17; 333,44 e 325,00 para os anos de entrega de 2024/2025 a 2028/2029." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

O raciocínio seção por seção, incluindo o que cada número precisaria para mudar, está em
[`docs/findings.md`](docs/findings.md) (em inglês).

## O que é e o que não é afirmado

**Afirmado.** Que os valores acima são o que os documentos citados contêm, como obtidos nas datas
registradas em `data/SOURCES.json`, e que a aritmética que os transforma nas frases do artigo é a
aritmética de `code/`.

**Não afirmado.**

- Nada sobre intenção nem sobre o que foi medido. Uma linha não tem o indicador de potência se
  nenhum resultado de potência foi submetido, aceito ou publicado com ela; o registro não diz qual
  dos casos. A projeção guarda um booleano, não os valores de potência, e recusa uma linha cujo indicador esteja ausente ou não seja booleano.
- As 1.971 linhas congeladas são 1.971 linhas de resultado, cada uma distinguida por ID de submissão, modelo e cenário;
  as 170 linhas da NVIDIA pertencem a 21 IDs de submissão e as 12 da Lenovo a dois. Doze linhas da
  v5.0 estão rotuladas `datacenter,edge` e ficam fora da contagem exata de datacenter.
- `_MaxQ` é um nome de diretório sob `closed/NVIDIA/results`; outro nome poderia esconder uma
  execução com medição de potência. Só o diretório H200 da v4.1 tem as subpastas `power/` e `ranging/`
  congeladas.
- Microsoft: a Tabela 15 cobre datacenters próprios sob controle operacional e deixa de fora locais
  abaixo de 1% do total; a Tabela 13 é um total regional mais amplo. Os 655.194 MWh são o que os
  locais da Tabela 15 não explicam, não prova de que nenhum local foi publicado em outro lugar. O
  documento não diz por que o Brasil está ausente.
- PJM: os relatórios de 2026/2027 e 2027/2028 afirmam que os preços liquidaram no teto; o texto de
  2028/2029 congelado aqui diz que as quatro zonas liquidaram a US$ 325,00 e não nomeia o teto. O teste confere quais três leilões estão marcados; não os compara com um teto publicado.
- As razões entre idiomas vêm de um modelo (Qwen3-8B), um benchmark (Belebele) e uma GPU; nada
  aqui testa se valem para outros modelos ou equipamentos, e os valores absolutos não podem ser
  extrapolados diretamente para sistemas de produção. O preprint ainda não foi revisado por pares.
- EIA: "17,9%" compara dois meses isolados (novembro de 2022 e junho de 2026), não médias anuais.
- Benchmarks fora do MLPerf Inference: Datacenter (Green500, SPECpower, outras suítes do MLPerf)
  não foram examinados.

**Congelado.** `data/` é o que as editoras disseram numa data, não um fluxo ao vivo. Relatório
movido deixa a Track 2 vermelha; uma mudança inesperada de digest falha a execução, enquanto uma fonte marcada como variável por natureza (a série da EIA) é apenas relatada.
O conjunto de dados que acompanha o estudo de Deng et al. e o texto do artigo estão ausentes de propósito, então a
ordem "segundo mais barato de 122" só se verifica na Track 2; veja
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integridade

```text
chain_hash = 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

Uma cadeia SHA-256 sobre 29 arquivos: os três pontos de entrada, `code/`, `tests/`, `data/` e
`output/results.json`. Recalcule e compare:

```bash
python make_provenance.py --verify
```

O selo mostra que esses arquivos são os versionados; não autentica quem os escreveu, quando uma
fonte foi lida nem que um valor está certo. Os elos por arquivo estão em
[`output/hash-chain.md`](output/hash-chain.md). O lockfile, a versão do Python, a documentação, os
README, o `pyproject.toml` e tudo em `assets/` ficam fora da cadeia, para que o selo sobreviva à
troca de máquina.

A Track 2 (`fetch_sources.py`) re-deriva as linhas do registro do MLPerf, os nomes dos sistemas da
NVIDIA, as linhas e posições da Tabela 5 de Deng, as linhas da Tabela 15 da Microsoft, os preços da
PJM e a série da EIA. Ela **não** reconfere a razão da Tabela 1 de Deng, os totais da Tabela 13 da
Microsoft, os indicadores de teto da PJM nem os diretórios `power/` e `ranging/`, e a última
linha os lista.

## Estrutura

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

## Autoria

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f2937.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-005580.svg)](http://lattes.cnpq.br/6905246706890561)

## Citação

Ainda sem DOI: este repositório está em pré-lançamento na versão `0.2.0`, e o primeiro release do
GitHub será o que o gera. Até lá, cite o commit que você executou (`git rev-parse HEAD`).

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

Quando o DOI existir, prefira o **DOI do conceito** para citar o projeto como um todo (ele sempre
resolve para a versão mais recente) e o **DOI da versão** para citar o estado exato que você
executou. Os metadados legíveis por máquina estão em [`CITATION.cff`](CITATION.cff),
[`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json).

## Licença

O código é [Apache-2.0](LICENSES/Apache-2.0.txt); texto e documentação são
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). Os termos de terceiros, e o que é ou não redistribuído de cada
fonte, estão no [`NOTICE`](NOTICE); os dados de outras editoras continuam sob os termos delas.

## Referências

- Deng et al., *The Language-Energy Divide*, [arXiv:2606.21869v1](https://arxiv.org/abs/2606.21869) (preprint)
- MLCommons, [MLPerf Inference: Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)
- Microsoft, [2026 Environmental Data Fact Sheet](https://aka.ms/SustainabilityFactsheet2026)
- PJM Interconnection, [Base Residual Auction reports](https://www.pjm.com/markets-and-operations/rpm)
- U.S. Energy Information Administration, [Open Data API](https://www.eia.gov/opendata/)
- Lawrence Berkeley National Laboratory, *2025 United States Data Center Energy Usage Report*, [DOI 10.71468/P1RP4F](https://doi.org/10.71468/P1RP4F)
