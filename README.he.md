<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="llm-memory-meter: ב-Qwen3.8-27B עם הקשר של 256K נוסחת הזיכרון שכולם חוזרים עליה מנבאת 320 GiB של מטמון KV; ה-config של המודל עצמו אומר 16.14 GiB, פי 19.8 פחות." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

**הנוסחה בשורה אחת שכולם חוזרים עליה ל"כמה זיכרון המודל הזה צריך" מעריכה ביתר, עד פי 20, את מטמון ה-KV של מודל היברידי מ-2026. התוכנית הזו קוראת את ‎`config.json`‎ של המודל עצמו ומדפיסה את שני המספרים זה לצד זה.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21941274.svg)](https://doi.org/10.5281/zenodo.21941274)
[![License: Apache 2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#התחלה-מהירה)
[![Tests: 60 passing](https://img.shields.io/badge/tests-60_passing-brightgreen.svg)](tests/)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18546/badge)](https://www.bestpractices.dev/projects/18546)

</div>

> [!IMPORTANT]
> **תוצאה.** ב-**Qwen3.8-27B**, עם ההקשר המלא של 256K, הנוסחה הנפוצה מנבאת **320 GiB** של מטמון KV. הארכיטקטורה
> המוצהרת של המודל גוררת **16.14 GiB**: הערכת יתר של נפח המטמון **פי 19.8**. כשמוסיפים את אותם משקלים Q4_K_M (15.82 GiB),
> הנפח הכולל מוערך ביתר **פי 10.5**. הנוסחה אינה שגויה, היא *מיושנת*: היא מתארת קשב רב-ראשי (Multi-Head), שכמעט אף
> מודל שיצא ב-2026 כבר אינו משתמש בו מההתחלה ועד הסוף.
>
> **תוקן כאן; גרסה 1.0.0 שפורסמה נושאת את השגיאה.** גרסה 1.0.0 הדפיסה פי 8.2 עבור Gemma 4 26B A4B משום שחייבה את חמש השכבות
> הגלובליות של המודל בשמונה ראשי מפתח/ערך, בעוד ה-config מצהיר על שניים (‎`num_global_key_value_heads`‎).
> ב-256K התוכנית המתוקנת מדפיסה פי 31.8 (טנזור אחד בכל שכבה, כפי שהיא קוראת את ‎`attention_k_eq_v`‎); עם שני טנזורים
> שמורים היה פי 15.9. ראו [‎`ERRATA.md`‎](ERRATA.md). התמונות כאן אינן מציגות את נתון Gemma.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="פי 19.8, הערכת-יתר של מטמון ה-KV של Qwen3.8-27B בהקשר של 256K; 16.14 GiB, המטמון שהארכיטקטורה שלו מצהירה עליו, מול 320 GiB; פי 10.5, הערכת-יתר של הנפח הכולל; 16 מתוך 64 שכבות שהמטמון שלהן גדל עם ההקשר." src="assets/brand/cards-he-light.svg" width="100%">
</picture>

זו התוכנית הנלווית למאמר
**[איך לדעת אם מודל בינה מלאכותית רץ על המחשב שלך — ולמה](https://ulissesflores.com/he/artigos/memoria-llm-local)**.
המספרים שהמאמר גוזר מה-config המוקפאים מחושבים בקוד של המאגר הזה ונבדקים באמצעות חבילת הבדיקות שלו; אחד מהם (Gemma 4)
היה שגוי ב-1.0.0 ותוקן כאן, כאמור למעלה.

> המאמר המקורי בפורטוגזית: [Como saber se um modelo de IA roda no seu computador — e por quê](https://ulissesflores.com/artigos/memoria-llm-local) ·
> גם ב-[English](https://ulissesflores.com/en/artigos/memoria-llm-local) ·
> [español](https://ulissesflores.com/es/artigos/memoria-llm-local) ·
> [italiano](https://ulissesflores.com/it/artigos/memoria-llm-local)

![מסוף: בדיקת השלמות ואחריה טבלת המטמון של Qwen3.8-27B מה-config המוקפא שלו](assets/demo/verify-light.gif#gh-light-mode-only)
![מסוף: בדיקת השלמות ואחריה טבלת המטמון של Qwen3.8-27B מה-config המוקפא שלו](assets/demo/verify-dark.gif#gh-dark-mode-only)

## איך לקרוא את המספרים

| מספר | מה הוא | מה הוא לא |
|---|---|---|
| 320 GiB | הנוסחה הנפוצה, מיושמת פשוטו כמשמעו: ‎`batch x context x layers x hidden_size x 2 x bytes`‎ | טעות חשבון. היא מדויקת לקשב רב-ראשי טהור שבו ‎`hidden_size`‎ = מספר הראשים כפול ממד הראש |
| 16.14 GiB | **המטען** של מטמון ה-KV שהארכיטקטורה המוצהרת גוררת (סוגי שכבות, GQA, מצב נשנה), אצווה 1, 2 בתים לאיבר | מה שמנוע מקצה בפועל. שום מודל אינו מורץ; המנוע מוסיף ערכי אקטיבציה, ריפוד ומאגרים |
| פי 19.8 | היחס בין שני מספרי המטמון ב-256K | יחס הזיכרון הכולל. עם משקלות Q4_K_M משני הצדדים היחס הוא פי 10.5 ב-256K ובערך פי 1.07 ב-1K |
| 0.14 GiB | מצב המטריצה הנשנה של 48 השכבות הליניאריות, שנגזר משדות תצורה | מדידה, או מצב שלם: מצב קונבולוציה, שקובץ התצורה רומז עליו, אינו נספר |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="Qwen3.8-27B בהקשר של 256K: מטמון KV של 320 GiB לפי הנוסחה הנפוצה מול 16.14 GiB לפי הארכיטקטורה המוצהרת; עם משקלות Q4_K_M, 335.82 מול 31.96 GiB." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

## התרומה

1. **מודל מטמון לארכיטקטורות מודרניות.** הוא קורא את ‎`layer_types`‎ ומחשב כל שכבה לפי מה שהיא שומרת: קשב מלא גדל
   תמיד, קשב בחלון נע נעצר בחלון, וקשב ליניארי (נשנה) שומר מצב בגודל קבוע. GQA ו-‎`K=V`‎ משותף מוחלים על רוחב
   המפתח/הערך, ואילו הנוסחה הנפוצה משתמשת ב-‎`hidden_size`‎.
2. **תמיד שני המספרים, אף פעם לא רק אחד.** המטרה אינה לפרסם מספר טוב יותר אלא להראות את הפער בין הנוסחה הנפוצה
   לארכיטקטורה המוצהרת, לכל מודל ולכל אורך הקשר, כדי שהקורא יבדוק במקום לסמוך.
3. **בדיקות אימות הניתנות להרצה.** המספרים של Qwen3.8-27B נמצאים ב-[‎`data/published-numbers.json`‎](data/published-numbers.json)
   וחבילת הבדיקות גוזרת אותם מחדש מה-config המוקפאים. התמונות למעלה מצוירות מ-[‎`output/results.json`‎](output/results.json)
   ונבדקות על ידי [‎`assets/brand/test_brand_numbers.py`‎](assets/brand/test_brand_numbers.py).

## במבט אחד

| | |
|---|---|
| **קלט** | ‎`config.json`‎ של כל מודל, מ-Hugging Face Hub או מקובץ מקומי |
| **פלט** | נפח המשקלות לכל פורמט כימות, מטמון KV לכל אורך הקשר, והנוסחה הנפוצה לצדו |
| **תלויות** | אין. הספרייה הסטנדרטית של Python 3.11+ בלבד (‎`pytest`‎ נדרש רק להרצת הבדיקות) |
| **רשת** | אופציונלית. ‎`--repo`‎ מוריד config; כל השאר רץ ללא חיבור מתוך ‎`configs/`‎ |
| **מודלים שנתמכים** | Multi-Head, Grouped-Query, חלון נע, ליניארי/נשנה, ‎`K=V`‎ משותף, והיברידיים שלהם (הגבולות ב-[‎`docs/algorithm.md`‎](docs/algorithm.md)) |
| **מה זה לא** | מנתח ביצועים בזמן ריצה. הוא אינו טוען או מריץ מודל לעולם; ראו [מה נטען ומה לא](#מה-נטען-ומה-לא) |

## התחלה מהירה

```bash
git clone https://github.com/ulissesflores/llm-memory-meter.git
cd llm-memory-meter

# כל מודל מ-Hugging Face Hub
python3 medidor.py --repo Qwen/Qwen3.8-27B

# או בלי רשת בכלל: שני המודלים של המאמר, מה-config המוקפאים
python3 medidor.py
```

הפלט הצפוי לדוגמה המפורטת:

```text
========================================================================
Qwen3.8-27B (the article's worked example)
========================================================================
layers: 64 -> {'linear_attention': 48, 'full_attention': 16}
hidden 5120 | heads 24 / kv 4 (GQA 6x) | head_dim 256

WEIGHTS:
  BF16                   55.56 GB |   51.75 GiB
  INT8                   27.78 GB |   25.87 GiB
  4-bit ideal            13.89 GB |   12.94 GiB
  Q4_K_M (4.89 bpw)      16.98 GB |   15.82 GiB

linear state: 3.0 MiB/layer x 48 = 0.14 GiB CONSTANT (does not grow with context)

cache at batch=1, 2 byte(s)/element:
   context |    viral formula |         real |  error
------------------------------------------------------
        1K |         1.25 GiB |     0.20 GiB |   6.2x
        8K |        10.00 GiB |     0.64 GiB |  15.6x
       32K |        40.00 GiB |     2.14 GiB |  18.7x
      128K |       160.00 GiB |     8.14 GiB |  19.7x
      256K |       320.00 GiB |    16.14 GiB |  19.8x
```

התוכנית והפלט שלה נשארים באנגלית (ראו [למה הקובץ נקרא ‎`medidor.py`‎](#למה-הקובץ-נקרא-medidorpy)). אפשרויות שימושיות:

```bash
python3 medidor.py --repo <repo> --bytes-cache 1   # מטמון מכומת ל-8 ביט: מקטין את החלק שגדל בחצי
python3 medidor.py --repo <repo> --batch 8         # 8 רצפים במקביל: מכפיל את המטמון ב-8
python3 medidor.py configs/Qwen3.8-27B.config.json --params 27781427952
```

## תוצאות

Qwen3.8-27B, אצווה 1, מטמון ב-BF16. "סה"כ" הוא סכום משקלי Q4_K_M (15.82 GiB) והמטמון, רצפה לשאלה אם המודל נכנס (תקורת המנוע נוספת).

| הקשר | הנוסחה הנפוצה | מטמון מוצהר | יחס המטמון | נפח כולל |
|---:|---:|---:|---:|---:|
| 1K | 1.25 GiB | 0.20 GiB | פי 6.2 | 16.0 GiB |
| 8K | 10.00 GiB | 0.64 GiB | פי 15.6 | 16.5 GiB |
| 32K | 40.00 GiB | 2.14 GiB | פי 18.7 | 18.0 GiB |
| 128K | 160.00 GiB | 8.14 GiB | פי 19.7 | 24.0 GiB |
| 256K | 320.00 GiB | 16.14 GiB | פי 19.8 | 32.0 GiB |

**למה הפער כל כך גדול ב-Qwen3.8-27B.** שלושה תיקונים מצטברים. רק 16 מתוך 64 השכבות הן קשב מלא; 48 האחרות נשנות
ושומרות 0.14 GiB קבועים, ותהיה השיחה ארוכה ככל שתהיה. רוחב המטמון הוא 1024 איברים (4 ראשי מפתח/ערך של 256), לא
‎`hidden_size`‎ = 5120. פי ארבעה פחות שכבות שגדלות, פי חמישה צר יותר: הגורם האסימפטוטי הוא 20. המנגנון ב-[‎`docs/algorithm.md`‎](docs/algorithm.md);
הקריאה מודל אחר מודל, עם הפגם של Gemma 4, ב-[‎`docs/findings.md`‎](docs/findings.md).

> [!WARNING]
> **Gemma 4 26B A4B.** גרסה 1.0.0 חייבה את חמש השכבות הגלובליות בשמונה ראשי מפתח/ערך; ה-config מצהיר על שניים
> (‎`num_global_key_value_heads`‎). ב-256K הפלט של 1.0.0 היה 10.10 GiB (פי 8.2); התוכנית המתוקנת מדפיסה 2.60 GiB
> (פי 31.8), טנזור אחד בכל שכבה; 5.20 GiB (פי 15.9) אם נשמרים שניים. איזו קריאה מממש מנוע אינו כתוב ב-config.
> גרסה 1.0.0 שפורסמה מכילה את השגיאה; התיקון המתוארך הוא [‎`ERRATA.md`‎](ERRATA.md).

## מה נטען ומה לא

**נטען.** מטען מטמון ה-KV ששתי הארכיטקטורות *מצהירות* עליו בקובצי ‎`config.json`‎ שלהן, כפי שנרשם ב-[‎`NOTICE`‎](NOTICE),
ונפחי המשקלות המחושבים ממספר פרמטרים רשום, תחת ההנחות המפורטות ב-[‎`docs/algorithm.md`‎](docs/algorithm.md). החשבון ניתן לשחזור
בידי כל אחד, ללא חיבור, מה-config המוקפאים.

**לא נטען.** שום מודל לא הורץ. אלה חסמים תחתונים תיאורטיים, לא מדידות ריצה: מנוע מקצה גם ערכי אקטיבציה, ריפוד ומאגרים, ואופן
האחסון של ‎`K=V`‎ משותף או של מצב נשנה אינו כתוב ב-config. "2 עד 3 GB תקורה" במאמר הם טווח מדווח, לא מספר שהתוכנית
גוזרת. מספר הפרמטרים של Qwen (27,781,427,952) ו-4.89 הביטים למשקל של Q4_K_M הם קלטים שנרשמו כאן, לא נגזרו
מה-config המוקפאים. המספרים של Gemma 4 ב-1.0.0 היו שגויים; ראו [‎`ERRATA.md`‎](ERRATA.md).

**מוקפא.** שני הקבצים ב-‎`configs/`‎ הם עותקים של קובצי התצורה במקור כפי שהמחבר הוריד אותם. תקצירי ה-SHA-256 שלהם חתומים; תאריך
ההורדה (2026-08-14) הוא רישום של המחבר, כי לא נשמר מזהה קומיט של המקור. ‎`pytest -m network`‎ משווה אותם ל-‎`main`‎
הנוכחי במקור.

## שלמות

שרשרת SHA-256 אחת חותמת את התוכנית, הבדיקות, ה-config המוקפאים, המספרים המוצהרים והתוצאות הנגזרות (תשעה קבצים;
‎`make_provenance.py`‎, המסמכים והתמונות אינם בה):

```bash
python3 make_provenance.py --verify
```

הריצו אותה **לפני** השחזור המלא: ‎`run_all.py`‎ בונה מחדש את החותם מהקבצים שהוא מוצא. ה-‎`chain_hash`‎ הנוכחי והתקצירים
לכל קובץ נמצאים ב-[‎`output/hash-chain.md`‎](output/hash-chain.md). שחזור מלא (חישוב מחדש, טענה, בדיקת הטענות, בנייה מחדש של
החותם, אימות החותם החדש):

```bash
pip install -r requirements.txt
python3 run_all.py
```

חוזה השחזור, כולל מה שאפשר ומה שאי אפשר להריץ מחדש: [‎`REPRODUCIBILITY.md`‎](REPRODUCIBILITY.md).

## מבנה

```text
medidor.py                   התוכנית (אפס תלויות, קובץ יחיד)
run_all.py                   מדידה -> results.json -> בדיקות -> חותם מקור
make_provenance.py           בנייה/אימות של שרשרת SHA-256
configs/                     קובצי config.json מקוריים ומוקפאים (המקור הראשוני)
data/published-numbers.json  המספרים שהמאמר מפרסם, עם סטיות מותרות
tests/                       55 בדיקות ללא חיבור + 2 בדיקות רשת אופציונליות מול המקור
assets/brand/                תמונות הדף הזה, מצוירות מ-output/results.json, ו-5 הבדיקות שלהן
assets/demo/                 הקלטות המסוף (תסריטי vhs ו-GIF)
docs/algorithm.md            איך המטמון מחושב, סוג שכבה אחר סוג שכבה, והגבולות שלו
docs/findings.md             מה שני המודלים מראים, כולל הפגם של Gemma 4
docs/adr/                    רישומי החלטות ארכיטקטורה
output/                      results.json, hash-chain.md, provenance.json
```

## למה הקובץ נקרא ‎`medidor.py`‎

*Medidor* בפורטוגזית פירושו "מד". המאמר פורסם תחילה בפורטוגזית ומדפיס ‎`python3 medidor.py`‎ בכל חמש מהדורות השפה
שלו, ולכן שם הקובץ נקבע לפי מה שהקורא כבר רואה לפניו. התוכנית, התיעוד והפלט שלה באנגלית.

## מחבר

**Carlos Ulisses Flores** — מנהל טכנולוגיות וחוקר ראשי, Codex Hash Research Laboratory;
מועמד לתואר שני בבינה מלאכותית, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

## איך לצטט

```bibtex
@software{flores_llm_memory_meter_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {llm-memory-meter: measuring the real memory footprint of a local LLM
               from its official configuration},
  year      = {2026},
  version   = {1.0.0},
  doi       = {10.5281/zenodo.21941274},
  publisher = {Zenodo},
  url       = {https://doi.org/10.5281/zenodo.21941274}
}
```

צטטו את **DOI המושג** שלמעלה, [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274), שמפנה תמיד לגרסה
האחרונה. כל release מקבל גם DOI של גרסה; השתמשו בו רק כשצריך להצביע על גרסה מסוימת. מטא-נתונים לקריאת מכונה:
[‎`CITATION.cff`‎](CITATION.cff) ו-[‎`codemeta.json`‎](codemeta.json). איך לתרום: [‎`CONTRIBUTING.he.md`‎](docs/community/CONTRIBUTING.he.md);
כללי התנהגות: [‎`CODE_OF_CONDUCT.he.md`‎](docs/community/CODE_OF_CONDUCT.he.md); אבטחה: [‎`SECURITY.md`‎](SECURITY.md) (באנגלית).

## רישיון

רישיון כפול. קוד המקור תחת **Apache-2.0** ([‎`LICENSES/Apache-2.0.txt`‎](LICENSES/Apache-2.0.txt)); התיעוד והנתונים
המוצהרים תחת **CC BY 4.0** ([‎`LICENSES/CC-BY-4.0.txt`‎](LICENSES/CC-BY-4.0.txt)). קובצי ה-config של המודלים ב-‎`configs/`‎
נשארים בתנאי המקור; ראו [‎`NOTICE`‎](NOTICE).

## מקורות

- [Qwen3.8-27B — כרטיס המודל והתצורה הרשמית](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Gemma 4 26B A4B — כרטיס המודל והתצורה הרשמית](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Ainslie et al., [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- Shazeer, [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)
- Yang et al., [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
- Gu & Dao, [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [llama.cpp — ביטים למשקל בכל פורמט כימות](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
- [תיעוד vLLM על מטמון KV מכומת](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
