<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="ברישומים של MLPerf Inference: Datacenter, ב-0 מתוך 170 שורות תוצאה של NVIDIA יש סימון הספק; ל-Lenovo יש 12 על B200." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![רישיון הקוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![רישיון הטקסט: CC BY 4.0](https://img.shields.io/badge/prose-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![בדיקות](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/)
[![ניתן לשחזור](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18564/badge)](https://www.bestpractices.dev/projects/18564)

`0.2.0` · טרום-פרסום, עדיין בלי DOI · [github.com/ulissesflores/ai-energy-claim-provenance](https://github.com/ulissesflores/ai-energy-claim-provenance)

</div>

> [!IMPORTANT]
> **ממצא.** ברישומים הקפואים של MLPerf Inference: Datacenter בסבבים ⁦v5.0⁩, ⁦v5.1⁩ ו-⁦v6.0⁩, ב-⁦170⁩ שורות תוצאה מופיעה NVIDIA כמגישה, ובאף אחת מהן אין את סימון ההספק של הרישום (`has_power`). ב-⁦v5.1⁩ ל-Lenovo יש ⁦12⁩ שורות עם הסימון הזה על B200. המספרים האלה מתארים מה הרישומים פרסמו; הם אינם אומרים אם נעשו מדידות הספק אחרות, ולא מדוע לשורה יש או אין סימון. תיקיות המערכת `_MaxQ` קיימות ברשימות של ⁦v4.0⁩ (H100) ושל ⁦v4.1⁩ (H200) ואינן מופיעות באף אחד משלושת הסבבים הבאים; בזו של ⁦v4.1⁩ יש תת-תיקיות ⁦`power/`⁩ ו-⁦`ranging/`⁩.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="0 מתוך 170 שורות תוצאה של NVIDIA למרכזי נתונים עם סימון הספק; 12 שורות תוצאה של Lenovo עם סימון הספק על B200 בגרסה v5.1; 179x אנרגיה לפשטו הדרומית מול אנגלית, כפי שמודפס בטבלה 1; 99.04% מהחשמל של Microsoft באמריקה הלטינית אינו שייך לאף מיקום ברשימת טבלה 15." src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

## המאמר

**פורטוגזית (pt-BR):** ⁦*O Brasil virou destino de data center e não mede o que eles gastam*⁩, פורסם ב-⁦2026-09-04⁩ ב-[ulissesflores.com/energia](https://ulissesflores.com/energia).

הוא פורסם גם באנגלית, בספרדית, באיטלקית ובעברית: [/energia-en](https://ulissesflores.com/energia-en) · [/energia-es](https://ulissesflores.com/energia-es) · [/energia-it](https://ulissesflores.com/energia-it) · [/energia-he](https://ulissesflores.com/energia-he).

</div>

> [!NOTE]
> המאגר הזה עלה לפני המאמר בכוונה: הפסקה האחרונה של המאמר מפנה לכאן, ולכן הכתובת הייתה צריכה להתקיים לפני שהטקסט יוכל לצטט אותה.

<div dir="rtl">

המאגר הזה הוא הליווי של אותו מאמר. כל נתון שהמאמר מחשב בעצמו נמצא כאן כקוד, עם בדיקה שמוודאת התאמה לערך שפורסם. ערך אחד מועתק במקום להיות מחושב מחדש, ה-⁦179x⁩ של טבלה ⁦1⁩ בפרה-פרינט של Deng ואחרים, והטבלה שלמטה אומרת איזה.

## מה המאגר תורם

1. **חמש קבוצות של מספרים שחושבו מחדש ממקורות ראשוניים**, וכל אחת מהן נתון שהמאמר גוזר ולא חוזר עליו: פער האנרגיה בין ⁦122⁩ שפות, סדרת חמשת מכרזי הקיבולת של PJM, השינוי במחיר החשמל למגורים בארה"ב, החשמל של מרכזי הנתונים של Microsoft לפי מיקום מול הסך האזורי, וספירת שורות התוצאה של NVIDIA עם סימון ההספק ברישומי MLPerf Inference: Datacenter.
2. **טבלת טענה לטענת-בדיקה.** `tests/test_article_numbers.py` מכיל ⁦31⁩ שורות, אחת לכל משפט או תווית איור שפורסמו, והיא מקשרת בין נוסח המאמר לערך שהקוד הזה גוזר. אם אין התאמה בין השניים, חבילת הבדיקות נהפכת לאדומה. היא אינה שומרת את טקסט המאמר: עריכה מאוחרת של המאמר לא תתגלה.
3. **תיעוד מקורות הנתונים בשני הכיוונים.** שרשרת ⁦SHA-256⁩ חותמת קוד, בדיקות, ראיות קפואות ותוצאות נגזרות; ו-`fetch_sources.py` חוזר אל המו"לים, מוריד מחדש את אחד-עשר המקורות וגוזר מחדש חלק מהראיות הקפואות מהמסמכים (הרשימה תחת [שלמות](#שלמות)).

</div>

## במבט מהיר

| קבוצה | המספר המרכזי | מקור ראשוני | מה נשמר כאן |
|---|---|---|---|
| פער האנרגיה בין שפות | 179x בין אנגלית לפשטו הדרומית (טבלה 1, מועתק; טבלה 5 נותנת 187.8x לאותו זוג) | Deng ואחרים, arXiv:2606.21869v1 | חמש שורות מטבלה 5 והיחס מטבלה 1; מערך הנתונים של המחברים (CC BY-NC-SA) חסר |
| מכרזי הקיבולת של PJM | 28.92 -> 269.92 -> 329.17 -> 333.44 -> 325.00 דולר למגה-וואט ליום | דוחות Base Residual Auction של PJM | חמישה מחירים ומשפט עוגן קצר לכל דוח |
| מחיר למגורים בארה"ב | +31.7% מממוצע 2020 לממוצע 2025 | EIA API v2, `electricity/retail-sales` | הסדרה כפי שהוגשה (נחלת הכלל) |
| Microsoft לפי מיקום | 655,194 MWh, 99.04% מהסך של אמריקה הלטינית, מחוץ לכל מיקום בטבלה 15 | Microsoft 2026 Environmental Data Fact Sheet | 29 השורות המועתקות של טבלה 15 ושלושה סכומים מטבלה 13 |
| סימון ההספק ב-MLPerf | 170 שורות תוצאה של NVIDIA, 0 עם הסימון | MLCommons `summary_results.json` (v5.0, v5.1, v6.0) | הטלה מסוננת של 1,971 שורות (Apache-2.0) |

<div dir="rtl">

## התחלה מהירה

</div>

<div dir="ltr">

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python make_provenance.py --verify
python run_all.py
```

</div>

<div dir="rtl">

קודם `--verify`: הוא משווה את הקבצים שבגרסה לחותם שבגרסה. `run_all.py` חוזר על הבדיקה הזאת ונעצר, בלי לכתוב דבר, אם קובץ חתום השתנה; הוא גם דוחה תוצאות נגזרות השונות מ-`output/results.json` שבגרסה. גרסה חדשה ששינתה את הראיות מריצה `python run_all.py --reseal`, שכותב מחדש את `output/results.json`, מריץ את הבדיקות וחותם את השרשרת **מחדש**. תהליך ה-CI מאמת קודם ונכשל בכל שינוי ב-`output/`.

הפלט הצפוי:

</div>

<div dir="ltr">

```text
provenance verified: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f (29 files)
results written: .../output/results.json (5 conjuntos)
107 passed
provenance written: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="הקלטת מסוף: make_provenance.py --verify מדפיס את החותם המאומת, ו-run_all.py מסתיים עם בדיקות שעברו וחותם שנכתב." src="assets/demo/verify-light.gif" width="100%">
</picture>

<div dir="rtl">

כדי לחזור אל המו"לים במקום לסמוך על `data/` נדרשים גישה לרשת ו-`pdftotext` (Poppler). ההורדות נכתבות לתיקייה זמנית שנמחקת בסיום ההרצה; `--keep` שם אותן ב-`sources/` במקום, מחליף קבצים בעלי אותו שם ואינו מסיר דבר אחר:

</div>

<div dir="ltr">

```bash
python fetch_sources.py
```

</div>

<div dir="rtl">

## תוצאות

</div>

| # | מה שפורסם במאמר | מה שנגזר כאן | סוג |
|---|---|---|---|
| 1 | נמדדו 122 שפות | `n_languages = 122` | מועתק |
| 2 | 179x בין אנגלית לפשטו הדרומית (טבלה 1) | `table_1_english_pashto_ratio = 179.0` | מועתק |
| 3 | 187.8x לאותו זוג (טבלה 5, מה שהאיור משרטט) | `table_5_english_pashto_ratio = 187.81` | חושב מחדש |
| 4 | פורטוגזית היא השנייה הזולה מבין 122, ב-1.47x מאנגלית | `rank = 2`, `ratio = 1.4667` | היחס חושב מחדש, הדירוג קפוא |
| 5 | Shan: 175x אנרגיה, דיוק 10.6% מול 94.6% באנגלית | `ratio = 175.41`, `accuracy = 10.6` | היחס חושב מחדש |
| 6 | סדרת PJM לאורך חמש שנות אספקה | `[28.92, 269.92, 329.17, 333.44, 325.00]` | מועתק |
| 7 | הקפיצה מהמכרז הראשון לשני | `+833.3%` | חושב מחדש |
| 8 | מחיר החשמל למגורים בארה"ב, 2020 עד 2025 | `13.16 -> 17.33 cents/kWh`, `+31.7%` | חושב מחדש |
| 9 | אותו דבר, מנובמבר 2022 עד יוני 2026 (שני חודשים בודדים) | `15.55 -> 18.34 cents/kWh`, `+17.9%` | חושב מחדש |
| 10 | 29 מיקומים של Microsoft שמסתכמים ב-15,931,489 MWh, 43% מצריכת החשמל של החברה | `located_sum = 15931489`, `share = 43.03%` | חושב מחדש |
| 11 | 661,556 פחות 6,362 הם 655,194 MWh, 99.04% מסך צריכת החשמל באזור | `unlocated = 655194`, `99.04%` | חושב מחדש |
| 12 | NVIDIA: 75 + 34 + 61 = 170 שורות תוצאה של מרכזי נתונים, 0 עם סימון הספק | `170`, `0` | נספר |
| 13 | Lenovo: 12 שורות עם סימון הספק על B200, v5.1 | `12`, `NVIDIA B200-SXM-180GB` | נספר |
| 14 | v6.0: אין שורת מרכז נתונים עם הסימון, 0 מתוך 465 | `0`, `465` | נספר |
| 15 | `_MaxQ` רק ב-v4.0 וב-v4.1 | `v4.0: 1`, `v4.1: 1`, `v5.0/v5.1/v6.0: 0` | נספר |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="מחיר הסליקה במכרז הקיבולת של PJM בדולרים למגה-וואט ליום: 28.92, 269.92, 329.17, 333.44 ו-325.00 עבור שנות האספקה 2024/2025 עד 2028/2029." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

<div dir="rtl">

הנימוק לפי סעיפים, כולל מה היה נדרש כדי להזיז כל מספר, נמצא ב-⁦[`docs/findings.md`](docs/findings.md)⁩ (באנגלית).

## מה נטען ומה לא

**נטען.** שהערכים שלמעלה הם מה שהמסמכים המצוטטים מכילים, כפי שהתקבלו בתאריכים שנרשמו ב-`data/SOURCES.json`, ושהחשבון שהופך אותם למשפטי המאמר הוא החשבון שב-`code/`.

**לא נטען.**

- דבר על כוונה או על מה שנמדד. לשורה אין סימון הספק אם לא הוגשה, לא התקבלה או לא פורסמה איתה תוצאת הספק; הרישום אינו אומר איזה מהמקרים. ההטלה שומרת ערך בוליאני ולא את ערכי ההספק, ודוחה שורה שהסימון שלה חסר או אינו בוליאני.
- ⁦1,971⁩ השורות הקפואות הן ⁦1,971⁩ שורות תוצאה, וכל אחת נבדלת לפי מזהה הגשה, מודל ותרחיש; ⁦170⁩ שורות NVIDIA שייכות ל-⁦21⁩ מזהי הגשה, ו-⁦12⁩ השורות של Lenovo לשניים. שתים-עשרה שורות של ⁦v5.0⁩ מסומנות `datacenter,edge` ונשארות מחוץ לספירה המדויקת של מרכזי הנתונים.
- `_MaxQ` הוא שם תיקייה תחת `closed/NVIDIA/results`; שם אחר עשוי להסתיר הרצה שכללה מדידת הספק. רק לתיקיית H200 של ⁦v4.1⁩ יש תת-תיקיות ⁦`power/`⁩ ו-⁦`ranging/`⁩ קפואות.
- Microsoft: טבלה ⁦15⁩ מכסה מרכזי נתונים בבעלות החברה תחת שליטה תפעולית ומשמיטה מיקומים מתחת ל-⁦1%⁩ מהסך; טבלה ⁦13⁩ היא סך אזורי רחב יותר. ⁦655,194⁩ ה-MWh הם מה שמיקומי טבלה ⁦15⁩ אינם מסבירים, ולא הוכחה שאף מיקום לא פורסם במקום אחר. המסמך אינו אומר מדוע ברזיל חסרה.
- PJM: הדוחות של ⁦2026/2027⁩ ושל ⁦2027/2028⁩ קובעים שהמחירים נסלקו בתקרה; הטקסט של ⁦2028/2029⁩ שקפוא כאן אומר שארבעת האזורים נסלקו ב-⁦325.00⁩ דולר ואינו מכנה את התקרה. הבדיקה מוודאת אילו שלושה מכרזים מסומנים; היא אינה משווה אותם לתקרה שפורסמה.
- היחסים בין השפות מגיעים ממודל אחד (Qwen3-8B), בנצ'מרק אחד (Belebele) ו-GPU אחד; דבר כאן אינו בודק שהם תקפים למודלים או לחומרה אחרים, ואין להסיק מכאן שהערכים המוחלטים תקפים במערכות ייצור. הפרה-פרינט טרם עבר ביקורת עמיתים.
- EIA: "⁦17.9%⁩" משווה שני חודשים בודדים (נובמבר ⁦2022⁩ ויוני ⁦2026⁩), לא ממוצעים שנתיים.
- בנצ'מרקים מחוץ ל-MLPerf Inference: Datacenter (Green500, SPECpower, חבילות MLPerf אחרות) לא נבדקו.

**קפוא.** `data/` הוא מה שהמו"לים אמרו בתאריך נתון, לא הזנה חיה. דוח שהוזז הופך את Track ⁦2⁩ לאדום; שינוי בלתי צפוי ב-digest מכשיל את ההרצה, ואילו מקור המסומן כמשתנה מטבעו (סדרת ה-EIA) רק מדווח. מערך הנתונים הנלווה למחקר של Deng ועמיתיו וטקסט המאמר חסרים בכוונה, ולכן הסדר "השנייה הזולה מבין ⁦122⁩" מאומת רק ב-Track ⁦2⁩; ראו ⁦[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)⁩.

## שלמות

</div>

<div dir="ltr">

```text
chain_hash = 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

</div>

<div dir="rtl">

שרשרת ⁦SHA-256⁩ אחת על ⁦29⁩ קבצים: שלוש נקודות הכניסה, `code/`, `tests/`, `data/` ו-`output/results.json`. חשבו מחדש והשוו:

</div>

<div dir="ltr">

```bash
python make_provenance.py --verify
```

</div>

<div dir="rtl">

החותם מראה שהקבצים האלה הם אלה שבגרסה; הוא אינו מאמת מי כתב אותם, מתי מקור נקרא או שערך נכון. החוליות לפי קובץ נמצאות ב-⁦[`output/hash-chain.md`](output/hash-chain.md)⁩. קובץ הנעילה, גרסת Python, התיעוד, קובצי ה-README, `pyproject.toml` וכל מה שב-`assets/` נמצאים מחוץ לשרשרת, כך שהחותם שורד מעבר בין מכונות.

Track ⁦2⁩ (`fetch_sources.py`) גוזר מחדש את שורות רישום MLPerf, את שמות המערכות של NVIDIA, את השורות והדירוגים של טבלה ⁦5⁩ של Deng, את שורות טבלה ⁦15⁩ של Microsoft, את מחירי PJM ואת סדרת EIA. הוא **אינו** בודק מחדש את היחס של טבלה ⁦1⁩ של Deng, את הסכומים של טבלה ⁦13⁩ של Microsoft, את סימוני התקרה של PJM ואת התיקיות ⁦`power/`⁩ ו-⁦`ranging/`⁩, והשורה האחרונה שלו מפרטת אותם.

## מבנה המאגר

</div>

<div dir="ltr">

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

</div>

<div dir="rtl">

## קרדיט

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f2937.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-005580.svg)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## ציטוט

עדיין בלי DOI: המאגר נמצא בטרום-פרסום בגרסה `0.2.0`, וההפצה הראשונה ב-GitHub תהיה זו שמנפיקה אותו. עד אז, צטטו את ה-commit שהרצתם (`git rev-parse HEAD`).

</div>

<div dir="ltr">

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

</div>

<div dir="rtl">

כשה-DOI ייווצר, העדיפו את ה-DOI המשותף לכל הגרסאות כדי לצטט את הפרויקט כולו (הוא מפנה תמיד לגרסה האחרונה), ואת ה-DOI של הגרסה כדי לצטט את המצב המדויק שהרצתם. המטא-נתונים לקריאת מכונה נמצאים ב-⁦[`CITATION.cff`](CITATION.cff)⁩, ב-⁦[`codemeta.json`](codemeta.json)⁩ וב-⁦[`.zenodo.json`](.zenodo.json)⁩.

## רישיון

הקוד ברישיון [⁦Apache-2.0⁩](LICENSES/Apache-2.0.txt); הטקסט והתיעוד ברישיון [⁦CC BY 4.0⁩](LICENSES/CC-BY-4.0.txt). תנאי הצדדים השלישיים, ומה מופץ מחדש מכל מקור ומה לא, נמצאים ב-⁦[`NOTICE`](NOTICE)⁩; הנתונים של מו"לים אחרים נשארים תחת התנאים שלהם.

## מקורות

</div>

- Deng et al., *The Language-Energy Divide*, [arXiv:⁦2606⁩.21869v1](https://arxiv.org/abs/2606.21869) (preprint)
- MLCommons, [MLPerf Inference: Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)
- Microsoft, [⁦2026⁩ Environmental Data Fact Sheet](https://aka.ms/SustainabilityFactsheet2026)
- PJM Interconnection, [Base Residual Auction reports](https://www.pjm.com/markets-and-operations/rpm)
- U.S. Energy Information Administration, [Open Data API](https://www.eia.gov/opendata/)
- Lawrence Berkeley National Laboratory, *⁦2025⁩ United States Data Center Energy Usage Report*, [DOI ⁦10.71468⁩/P1RP4F](https://doi.org/10.71468/P1RP4F)
