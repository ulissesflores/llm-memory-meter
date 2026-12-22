<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="llm-memory-meter: su Qwen3.8-27B con contesto di 256K la formula di memoria che tutti ripetono prevede 320 GiB di cache KV; il config del modello stesso dice 16,14 GiB, 19,8x in meno." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**La formula di una riga che tutti condividono per "di quanta memoria ha bisogno questo LLM" sovrastima fino a 20x la cache KV di un modello ibrido del 2026. Questo programma legge il `config.json` del modello stesso e stampa i due numeri affiancati.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21941274.svg)](https://doi.org/10.5281/zenodo.21941274)
[![License: Apache 2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#avvio-rapido)
[![Tests: 60 passing](https://img.shields.io/badge/tests-60_passing-brightgreen.svg)](tests/)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18546/badge)](https://www.bestpractices.dev/projects/18546)

</div>

> [!IMPORTANT]
> **Risultato.** Su **Qwen3.8-27B**, con il contesto pieno di 256K, la formula ripetuta prevede **320 GiB** di cache KV.
> L'architettura dichiarata del modello ne implica **16,14 GiB**: **19,8x** di sovrastima della cache. Sommando gli
> stessi pesi Q4_K_M (15,82 GiB), l'ingombro totale è sovrastimato di **10,5x**. La formula non è sbagliata, è
> *superata*: descrive l'Attenzione Multi-Head, che quasi nessun modello uscito nel 2026 usa ancora dall'inizio alla fine.
>
> **Corretto qui; la 1.0.0 pubblicata contiene l'errore.** La versione 1.0.0 ha stampato 8,2x per Gemma 4 26B A4B perché addebitava le
> cinque teste globali del modello per otto teste di chiave/valore, mentre il suo config ne dichiara due (`num_global_key_value_heads`).
> A 256K il programma corretto stampa 31,8x (un tensore memorizzato in ogni livello, come legge `attention_k_eq_v`); con due tensori
> sarebbero 15,9x. Vedi [`ERRATA.md`](ERRATA.md). Le immagini qui non mostrano il dato di Gemma.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="19,8x, sovrastima della cache KV di Qwen3.8-27B con contesto di 256K; 16,14 GiB, la cache che la sua architettura dichiara, contro 320 GiB; 10,5x, sovrastima dell'ingombro totale; 16 livelli su 64 la cui cache cresce con il contesto." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Questo è il programma complementare dell'articolo
**[Come capire se un modello di IA gira sul tuo computer — e perché](https://ulissesflores.com/it/artigos/memoria-llm-local)**.
I numeri che l'articolo ricava dai config congelati sono calcolati dal codice di questo repository e verificati dalla sua
suite di test; uno di essi (Gemma 4) era sbagliato nella 1.0.0 ed è corretto qui, come detto sopra.

> Articolo originale in portoghese: [Como saber se um modelo de IA roda no seu computador — e por quê](https://ulissesflores.com/artigos/memoria-llm-local) ·
> anche in [English](https://ulissesflores.com/en/artigos/memoria-llm-local) ·
> [español](https://ulissesflores.com/es/artigos/memoria-llm-local) ·
> [עברית](https://ulissesflores.com/he/artigos/memoria-llm-local)

![Terminale: il controllo di integrità e poi la tabella della cache di Qwen3.8-27B dal suo config congelato](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminale: il controllo di integrità e poi la tabella della cache di Qwen3.8-27B dal suo config congelato](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Come leggere questi numeri

| Numero | Che cos'è | Che cosa non è |
|---|---|---|
| 320 GiB | La formula ripetuta applicata alla lettera: `batch x context x layers x hidden_size x 2 x bytes` | Un errore di aritmetica. È esatta per l'Attenzione Multi-Head pura in cui `hidden_size` = teste x dimensione della testa |
| 16,14 GiB | Il **carico utile** di cache KV che l'architettura dichiarata implica (tipi di livello, GQA, stato ricorrente), batch 1, 2 byte per elemento | Ciò che un motore alloca. Nessun modello viene eseguito; il motore aggiunge attivazioni, padding e buffer |
| 19,8x | Rapporto dei due numeri di cache a 256K | Rapporto della memoria totale. Con i pesi Q4_K_M in entrambi, il rapporto è 10,5x a 256K e circa 1,07x a 1K |
| 0,14 GiB | Lo stato matriciale ricorrente dei 48 livelli lineari, ricavato da campi di configurazione | Una misurazione o uno stato completo: uno stato di convoluzione, che il config lascia intuire, non è contato |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Qwen3.8-27B con contesto di 256K: cache KV di 320 GiB secondo la formula ripetuta contro 16,14 GiB secondo l'architettura dichiarata; con i pesi Q4_K_M, 335,82 contro 31,96 GiB." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Qual è il contributo

1. **Un modello di cache per le architetture moderne.** Legge `layer_types` e calcola ogni livello per ciò che conserva:
   l'attenzione piena cresce sempre, quella a finestra scorrevole si ferma alla finestra, e l'attenzione lineare
   (ricorrente) mantiene uno stato di dimensione costante. GQA e `K=V` condiviso si applicano alla larghezza di
   chiave/valore, dove la formula ripetuta usa `hidden_size`.
2. **Sempre i due numeri, mai uno solo.** Lo scopo non è pubblicare una cifra migliore, ma mostrare la distanza tra la
   formula ripetuta e l'architettura dichiarata, per modello e per lunghezza di contesto, perché il lettore verifichi
   invece di fidarsi.
3. **Asserzioni eseguibili.** Le cifre di Qwen3.8-27B stanno in [`data/published-numbers.json`](data/published-numbers.json)
   e la suite di test le ricava di nuovo dai config congelati. Le immagini qui sopra sono generate a partire da
   [`output/results.json`](output/results.json) e verificate da [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py).

## In sintesi

| | |
|---|---|
| **Ingresso** | Il `config.json` di qualsiasi modello, dall'Hugging Face Hub o da un file locale |
| **Uscita** | Ingombro dei pesi per formato di quantizzazione, cache KV per lunghezza di contesto, e la formula ripetuta accanto |
| **Dipendenze** | Nessuna. Solo la libreria standard di Python 3.11+ (`pytest` serve solo per eseguire i test) |
| **Rete** | Facoltativa. `--repo` scarica un config; tutto il resto funziona offline da `configs/` |
| **Modelli gestiti** | Multi-Head, Grouped-Query, finestra scorrevole, lineare/ricorrente, `K=V` condiviso e ibridi (limiti in [`docs/algorithm.md`](docs/algorithm.md)) |
| **Che cosa non è** | Un profiler di esecuzione. Non carica né esegue mai un modello; vedi [Che cosa si afferma e che cosa no](#che-cosa-si-afferma-e-che-cosa-no) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/llm-memory-meter.git
cd llm-memory-meter

# Qualsiasi modello dell'Hugging Face Hub
python3 medidor.py --repo Qwen/Qwen3.8-27B

# Oppure, senza rete: i due modelli dell'articolo, dai config congelati
python3 medidor.py
```

Uscita attesa per l'esempio svolto:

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

Il programma e la sua uscita restano in inglese (vedi [Perché il file si chiama `medidor.py`](#perché-il-file-si-chiama-medidorpy)).
Opzioni utili:

```bash
python3 medidor.py --repo <repo> --bytes-cache 1   # cache quantizzata a 8 bit: dimezza la parte che cresce
python3 medidor.py --repo <repo> --batch 8         # 8 sequenze simultanee: moltiplica la cache per 8
python3 medidor.py configs/Qwen3.8-27B.config.json --params 27781427952
```

## Risultati

Qwen3.8-27B, batch 1, cache in BF16. Il totale è la somma dei pesi Q4_K_M (15,82 GiB) e della cache, un limite inferiore per sapere se il
modello ci sta (il sovraccarico del motore si aggiunge).

| Contesto | Formula ripetuta | Cache dichiarata | Rapporto della cache | Ingombro totale |
|---:|---:|---:|---:|---:|
| 1K | 1,25 GiB | 0,20 GiB | 6,2x | 16,0 GiB |
| 8K | 10,00 GiB | 0,64 GiB | 15,6x | 16,5 GiB |
| 32K | 40,00 GiB | 2,14 GiB | 18,7x | 18,0 GiB |
| 128K | 160,00 GiB | 8,14 GiB | 19,7x | 24,0 GiB |
| 256K | 320,00 GiB | 16,14 GiB | 19,8x | 32,0 GiB |

**Perché la distanza è così grande su Qwen3.8-27B.** Si combinano tre correzioni. Solo 16 dei suoi 64 livelli sono di
attenzione piena; gli altri 48 sono ricorrenti e conservano 0,14 GiB fissi, per quanto lunga sia la conversazione. La
cache è larga 1024 elementi (4 teste di chiave/valore da 256), non `hidden_size` = 5120. Quattro volte meno livelli che
crescono, cinque volte più stretta: il fattore asintotico è 20. Il meccanismo è in [`docs/algorithm.md`](docs/algorithm.md);
la lettura modello per modello, con il difetto di Gemma 4, in [`docs/findings.md`](docs/findings.md).

> [!WARNING]
> **Gemma 4 26B A4B.** La versione 1.0.0 addebitava i cinque livelli globali per otto teste di chiave/valore; il config ne dichiara due
> (`num_global_key_value_heads`). A 256K l'output della 1.0.0 era 10,10 GiB (8,2x); il programma corretto stampa 2,60 GiB
> (31,8x), un tensore memorizzato in ogni livello; 5,20 GiB (15,9x) se sono due. Quale lettura implementi un motore non è nel
> config. La 1.0.0 pubblicata contiene l'errore; la correzione datata è [`ERRATA.md`](ERRATA.md).

## Che cosa si afferma e che cosa no

**Si afferma.** Il carico utile della cache KV che le architetture dei due modelli *dichiarano* nei loro `config.json`,
come registrato in [`NOTICE`](NOTICE), e gli ingombri dei pesi calcolati da un numero di parametri registrato, con le
ipotesi elencate in [`docs/algorithm.md`](docs/algorithm.md). L'aritmetica è riproducibile da chiunque, offline, dai config congelati.

**Non si afferma.** Nessun modello è stato eseguito. Sono limiti inferiori teorici, non misure di esecuzione: un motore alloca
anche attivazioni, padding e buffer, e come conservi `K=V` condiviso o uno stato ricorrente non sta nel config. I "2-3 GB
di sovraccarico" dell'articolo sono un intervallo riportato, non una cifra che questo programma ricavi. Il numero di
parametri di Qwen (27.781.427.952) e i 4,89 bit per peso di Q4_K_M sono ingressi registrati qui, non ricavati dai config
congelati. Le cifre di Gemma 4 della 1.0.0 erano sbagliate; vedi [`ERRATA.md`](ERRATA.md).

**Congelato.** I due file in `configs/` sono copie dei config di origine come l'autore li ha acquisiti. I loro digest SHA-256 sono
sigillati; la data di acquisizione (2026-08-14) è quella annotata dall'autore, perché non è stato conservato alcun
identificatore di commit dell'origine. `pytest -m network` li confronta con l'attuale `main` dell'origine.

## Integrità

Un'unica catena SHA-256 sigilla il programma, i test, i config congelati, i numeri dichiarati e i risultati derivati
(nove file; `make_provenance.py`, i documenti e le immagini non ne fanno parte):

```bash
python3 make_provenance.py --verify
```

Lo si esegua **prima** della replica completa: `run_all.py` rifà il sigillo dai file che trova. Il `chain_hash` attuale e
i digest per file sono in [`output/hash-chain.md`](output/hash-chain.md). Replica completa (ricalcolare, verificare le asserzioni,
rifare il sigillo, verificare il sigillo nuovo):

```bash
pip install -r requirements.txt
python3 run_all.py
```

Contratto di riproduzione, con ciò che si può e ciò che non si può rifare: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Struttura

```text
medidor.py                   il programma (zero dipendenze, file unico)
run_all.py                   misurare -> results.json -> test -> sigillo di provenienza
make_provenance.py           costruire/verificare la catena SHA-256
configs/                     config.json originali congelati (la fonte primaria)
data/published-numbers.json  i numeri che l'articolo pubblica, con tolleranze
tests/                       55 test offline + 2 controlli di rete facoltativi contro l'origine
assets/brand/                le immagini di questa pagina, disegnate da output/results.json, e i loro 5 test
assets/demo/                 le registrazioni del terminale (copioni vhs e GIF)
docs/algorithm.md            come si calcola la cache, tipo di livello per tipo di livello, e i suoi limiti
docs/findings.md             che cosa mostrano i due modelli, compreso il difetto di Gemma 4
docs/adr/                    registri delle decisioni di architettura
output/                      results.json, hash-chain.md, provenance.json
```

## Perché il file si chiama `medidor.py`

*Medidor* in portoghese significa "meter" o "gauge". L'articolo è uscito prima in portoghese e stampa `python3 medidor.py`
in tutte e cinque le sue edizioni linguistiche, quindi il nome del file è fissato da ciò che il lettore ha già davanti.
Il programma, la sua documentazione e la sua uscita sono in inglese.

## Autore

**Carlos Ulisses Flores** — CTO e Ricercatore Capo, Codex Hash Research Laboratory;
candidato MSc in IA, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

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

Si citi il **DOI del concetto** qui sopra, [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274), che risolve
sempre all'ultima versione. Ogni release riceve anche un DOI di versione; lo si usi solo per indicare una versione
precisa. Metadati leggibili dalle macchine: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json). Come
contribuire: [`CONTRIBUTING.it.md`](docs/community/CONTRIBUTING.it.md); condotta:
[`CODE_OF_CONDUCT.it.md`](docs/community/CODE_OF_CONDUCT.it.md); sicurezza: [`SECURITY.md`](SECURITY.md) (in inglese).

## Licenza

Doppia licenza. Codice sorgente sotto **Apache-2.0** ([`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)); documentazione
e dati dichiarati sotto **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). I config dei modelli in
`configs/` restano sotto i termini dell'origine; vedi [`NOTICE`](NOTICE).

## Riferimenti

- [Qwen3.8-27B — scheda del modello e configurazione ufficiale](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Gemma 4 26B A4B — scheda del modello e configurazione ufficiale](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Ainslie et al., [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- Shazeer, [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)
- Yang et al., [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
- Gu & Dao, [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [llama.cpp — bit per peso di ogni formato di quantizzazione](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
- [Documentazione di vLLM sulla cache KV quantizzata](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
