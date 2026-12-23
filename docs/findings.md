# Findings

One section per set: what the article publishes, how this repository derives it,
and what would move the number. The table of claims,
31 published values against the derived ones, is `tests/test_article_numbers.py`. A value is either
*transcribed* from a document, *recomputed* by arithmetic over transcribed
values, or *counted* over frozen rows; the README table says which.

## 1. The 122-language energy divide

**Published.** The measured spread between the cheapest and the most expensive
of 122 languages is 179x. Portuguese is the second cheapest, at 1.47x English.
Shan spends 175x the energy of English to answer correctly 10.6 percent of the
time, against 94.6 percent for English.

**Derived.** Table 5 of the preprint gives total energy in joules per language.
Ratios are that total divided by the 16,762.1 J of English; ranks are the
position in the list sorted by that total. Only five rows of Table 5 are frozen,
so the rank of Portuguese among the 122 is a frozen value in Track 1 and is
re-derived over all 122 rows in Track 2 only. The 179x of Table 1 is
**transcribed**, not recomputed: the repository holds no Table 1 operands, and
Track 2 does not re-check it.

**Two published values for one pair, on purpose.** Table 1 prints 179x for
English against Southern Pashto; Table 5 gives 187.8x for the same pair, over
different absolute totals. The paper does not say why the two differ and neither
does this repository: what is recorded is that both are published. The article
uses 179x - the value the authors sign - in the body and 188x in the figure,
which declares that it draws Table 5. `test_the_two_published_english_pashto_ratios_stay_distinct` exists to
stop anyone averaging them.

**What would move it.** A different model, benchmark or GPU. The figures come
from one model (Qwen3-8B) on one benchmark (Belebele) on an academic GPU read by
hardware counter; nothing in this repository tests whether the ratios hold
elsewhere, no absolute figure applies to production systems, and the paper is a
preprint without peer review.

## 2. Five PJM capacity auctions

**Published.** The series of RTO clearing prices, in dollars per MW-day: 28.92,
269.92, 329.17, 333.44, 325.00 - a 833.3 percent jump on the first step and
three consecutive auctions flagged as clearing at the cap.

**Derived.** Each Base Residual Auction report states its own delivery year and
restates the year before in the same summary table, so four reports yield five
prices with one overlap each. `fetch_sources.py` refuses to continue if two
reports disagree about a shared year.

**The cap flag is weaker than the prices.** The 2026/2027 and 2027/2028 reports
say all prices cleared at the cap. The 2028/2029 text frozen here says all four
zones cleared at $325.00 and does not name the cap, so its flag is the
author's reading. The test checks which three auctions are flagged, and that the two later reports and the price carry the cap wording; it does not compare them with a published cap, and Track 2 does not re-check the flags.

**What would move it.** A later auction extends the series; PJM revising a
report changes its digest, which Track 2 reports.

## 3. The US residential electricity price

**Published.** About 32 percent between 2020 and 2025, and about 18 percent
from November 2022 to June 2026, the latest month in the frozen series.

**Derived.** Simple arithmetic mean of the monthly values inside each calendar
year, in nominal cents per kWh - not adjusted for inflation, not weighted by
sales volume. That rule is pinned in `code/eia.py` because a different rule
gives a different number for the same series. The second figure compares two
single months, not annual means, and the annual mean refuses a year with fewer
than twelve months.

**What would move it.** The EIA revising a past month. Track 2 checks that every
frozen month is still published, lists every revision and prints the 2020 to 2025
variation on the frozen and on the live series. On 2026-12-22 the EIA had revised
15 of the 306 frozen months (January 2025 to June 2026; the largest, April 2025,
went from 17.55 to 17.20 cents per kWh): the variation is 31.72 percent on the
frozen series and 31.21 percent on the live one, so "about 32" becomes "about 31"
when rounded. The frozen file is the evidence as retrieved on 2026-09-02 and is not
edited; the article's figure follows it.

## 4. Microsoft datacenter electricity, by location

**Published.** Table 15 lists 29 locations summing to 15,931,489 MWh, 43 percent
of the company's electricity. Only one of the 29 is in Latin America -
Queretaro, at 6,362 MWh - while Table 13 reports 661,556 MWh for the region.
The subtraction leaves 655,194 MWh, 99.04 percent of the regional
total, that the Table 15 locations do not account for.

**Derived.** The 29 rows are summed; the regional figure comes from Table 13 of
the same document; the share is one division. The two tables do not cover the
same population: Table 13 is a regional total, Table 15 lists a subset of
datacenters. The result is what the listed locations do not account for, not a
proof that the document publishes no location for it. The code selects the Latin American rows by country (19 countries listed in `code/microsoft.py`), and only Queretaro (Mexico) is among the 29 locations; Track 2 re-checks the Table 15
rows but not the Table 13 totals.

**The caveat travels with the number.** Table 15 covers only Microsoft-owned
datacenters under operational control and excludes locations that collectively
represent less than 1 percent of the total. The absence of Brazil is consistent
with leased capacity or with that threshold, and the document does not say
which. This repository records the absence, not a cause.

## 5. Measured power in MLPerf Inference: Datacenter

**Published.** NVIDIA submitted 75, 34 and 61 datacenter results in rounds v5.0,
v5.1 and v6.0 - 170 in total - none carrying measured power. Lenovo did measure
on Blackwell: 12 results on B200 in v5.1. In v6.0 no submitter measured power at
all, 0 of 465. NVIDIA measured in the previous generation: `_MaxQ` systems exist
for H100 in v4.0 and H200 in v4.1 and for no round after.

**Derived.** A row counts as NVIDIA when `submitter == "NVIDIA"` and as
datacenter when `suite == "datacenter"`. "Carrying measured power" means the
ledger's `has_power` flag is true; the frozen projection stores that flag as a
boolean read strictly (a missing field or a value that is not a boolean stops the
parser instead of counting as true or false), and the power values themselves are
not kept. The 1,971 frozen rows are 1,971 result lines, each told apart by
submission ID, model and scenario; NVIDIA's 170 rows span 21
submission IDs and Lenovo's 12 span two; twelve v5.0 rows carry the suite
`datacenter,edge` and are outside the exact datacenter count. Both filters matter: NVIDIA also
submits a handful of edge rows - zero, one and two across the three rounds -
which sit outside the claim and are reported separately, also without power.

**How common the flag is.** Not in the article: over all submitters, the flag is on 19 of 905 datacenter rows in
v5.0 (all Fujitsu), 12 of 586 in v5.1 (all Lenovo) and 0 of 465 in v6.0. That is 31 of 1,956 rows and two of the 40
names in the `submitter` field, so a submitter without the flag is the usual case in these rounds.

**The `_MaxQ` evidence is a directory listing.** Rounds v4.0 and v4.1 predate
the `summary_results.json` ledger, so the evidence there is the list of system
directories under `closed/NVIDIA/results`, plus the `power/` and `ranging/`
directories that MLPerf Power requires, recorded in
`data/mlperf_nvidia_systems.json`.

**What is not claimed.** Nothing about intent. The ledger records what was
submitted, not why. And nothing about benchmarks outside MLPerf Inference:
Datacenter - Green500, SPECpower and the other MLPerf suites were not examined.
