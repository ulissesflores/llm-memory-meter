<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="llm-memory-meter: on Qwen3.8-27B at 256K context the shared memory formula predicts 320 GiB of KV cache; the model's own config says 16.14 GiB, 19.8x less." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**The one-line formula everyone shares for "how much memory does this LLM need" overestimates the KV cache of a 2026 hybrid model by up to 20x. This program reads the model's own `config.json` and prints both numbers side by side.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21941274.svg)](https://doi.org/10.5281/zenodo.21941274)
[![License: Apache 2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#quick-start)
[![Tests: 60 passing](https://img.shields.io/badge/tests-60_passing-brightgreen.svg)](tests/)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18546/badge)](https://www.bestpractices.dev/projects/18546)

</div>

> [!IMPORTANT]
> **Result.** On **Qwen3.8-27B** at its full 256K context, the widely shared formula predicts **320 GiB** of KV cache.
> The model's declared architecture implies **16.14 GiB**: a **19.8x** overestimate of the cache. Added to the same
> Q4_K_M weights (15.82 GiB), the whole footprint is overestimated **10.5x**. The formula is not wrong, it is
> *outdated*: it describes Multi-Head Attention, which almost no model shipping in 2026 still uses throughout.
>
> **Corrected here; the published 1.0.0 carries the error.** Version 1.0.0 printed 8.2x for Gemma 4 26B A4B because it charged
> the model's five global layers for eight key/value heads, while its config declares two (`num_global_key_value_heads`).
> At 256K the corrected program prints 31.8x (one stored tensor on every layer, as it reads `attention_k_eq_v`); two stored
> tensors would give 15.9x. See [`ERRATA.md`](ERRATA.md). The pictures here do not show the Gemma figure.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="19.8x, overestimate of the KV cache of Qwen3.8-27B at 256K context; 16.14 GiB, the cache its architecture declares, against 320 GiB; 10.5x, overestimate of the whole footprint; 16 of 64 layers whose cache grows with the context." src="assets/brand/cards-en-light.svg" width="100%">
</picture>

This is the companion program for the article
**[How to know if an AI model runs on your computer — and why](https://ulissesflores.com/en/artigos/memoria-llm-local)**.
The numbers the article derives from the frozen configs are computed by the code in this repository and asserted by
its test suite; one of them (Gemma 4) was wrong in 1.0.0 and is corrected here, as stated above.

> Artigo original em português: **[Como saber se um modelo de IA roda no seu computador — e por quê](https://ulissesflores.com/artigos/memoria-llm-local)** ·
> También en [español](https://ulissesflores.com/es/artigos/memoria-llm-local) ·
> [italiano](https://ulissesflores.com/it/artigos/memoria-llm-local) ·
> [עברית](https://ulissesflores.com/he/artigos/memoria-llm-local)

![Terminal: the integrity check, then the cache table of Qwen3.8-27B from its frozen config](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: the integrity check, then the cache table of Qwen3.8-27B from its frozen config](assets/demo/verify-dark.gif#gh-dark-mode-only)

## How to read these numbers

| Number | What it is | What it is not |
|---|---|---|
| 320 GiB | The shared formula applied literally: `batch x context x layers x hidden_size x 2 x bytes` | A mistake of arithmetic. It is exact for pure Multi-Head Attention in which `hidden_size` = heads x head dimension |
| 16.14 GiB | The KV cache **payload** the declared architecture implies (layer types, GQA, recurrent state), batch 1, 2 bytes per element | What an engine allocates. No model is run; an engine adds activations, padding and buffers |
| 19.8x | Ratio of the two cache numbers at 256K | A ratio of whole memory. With Q4_K_M weights in both, the ratio is 10.5x at 256K and about 1.07x at 1K |
| 0.14 GiB | The recurrent matrix state of the 48 linear layers, derived from configuration fields | A measurement, or a complete state: a convolution state, which the config hints at, is not counted |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Qwen3.8-27B at 256K context: KV cache 320 GiB by the shared formula against 16.14 GiB by the declared architecture; with Q4_K_M weights, 335.82 against 31.96 GiB." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## What this contributes

1. **A cache model for modern architectures.** It reads `layer_types` and computes each layer by what it stores: full
   attention grows forever, sliding-window attention stops at the window, and linear (recurrent) attention keeps a
   constant-size state. Grouped-Query Attention and shared `K=V` are applied to the key/value width, where the shared
   formula uses `hidden_size`.
2. **Both numbers, never just one.** The point is not a better figure; it is the gap between the shared formula and the
   declared architecture, per model and per context length, so the reader can check the claim instead of trusting it.
3. **Executable assertions.** The Qwen3.8-27B figures live in [`data/published-numbers.json`](data/published-numbers.json)
   and are re-derived by the test suite from the frozen configs. The pictures above are drawn from
   [`output/results.json`](output/results.json) and checked by [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py).

## At a glance

| | |
|---|---|
| **Input** | Any model's `config.json`, from the Hugging Face Hub or a local file |
| **Output** | Weight footprint per quantization format, KV cache per context length, and the shared formula next to it |
| **Dependencies** | None. Python 3.11+ standard library only (`pytest` is needed only to run the tests) |
| **Network** | Optional. `--repo` downloads a config; everything else runs offline from `configs/` |
| **Models handled** | Multi-Head, Grouped-Query, sliding-window, linear/recurrent, shared `K=V`, and hybrids of these (see the limits in [`docs/algorithm.md`](docs/algorithm.md)) |
| **What it is not** | A runtime profiler. It never loads or executes a model; see [What is and isn't claimed](#what-is-and-isnt-claimed) |

## Quick start

```bash
git clone https://github.com/ulissesflores/llm-memory-meter.git
cd llm-memory-meter

# Any model on the Hugging Face Hub
python3 medidor.py --repo Qwen/Qwen3.8-27B

# Or, with no network at all: the two models from the article, from frozen configs
python3 medidor.py
```

Expected output for the worked example:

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

Useful options:

```bash
python3 medidor.py --repo <repo> --bytes-cache 1   # 8-bit quantized cache: halves the growing part
python3 medidor.py --repo <repo> --batch 8         # 8 concurrent sequences: multiplies the cache by 8
python3 medidor.py configs/Qwen3.8-27B.config.json --params 27781427952
```

## Results

Qwen3.8-27B, batch 1, BF16 cache. "Total" is the Q4_K_M weights (15.82 GiB) plus the cache, a floor for whether the model fits
(engine overhead comes on top).

| Context | Shared formula | Declared cache | Cache ratio | Total footprint |
|---:|---:|---:|---:|---:|
| 1K | 1.25 GiB | 0.20 GiB | 6.2x | 16.0 GiB |
| 8K | 10.00 GiB | 0.64 GiB | 15.6x | 16.5 GiB |
| 32K | 40.00 GiB | 2.14 GiB | 18.7x | 18.0 GiB |
| 128K | 160.00 GiB | 8.14 GiB | 19.7x | 24.0 GiB |
| 256K | 320.00 GiB | 16.14 GiB | 19.8x | 32.0 GiB |

**Why the gap is so large on Qwen3.8-27B.** Three corrections compound. Only 16 of its 64 layers are full attention;
the other 48 are recurrent and hold a fixed 0.14 GiB however long the conversation gets. The cache is 1024 elements wide
(4 key/value heads of 256), not `hidden_size` = 5120. Four times fewer growing layers, five times narrower: the
asymptotic factor is 20. The mechanism is in [`docs/algorithm.md`](docs/algorithm.md); the model-by-model reading, with
the Gemma 4 defect, is in [`docs/findings.md`](docs/findings.md).

> [!WARNING]
> **Gemma 4 26B A4B.** Version 1.0.0 charged its five global layers for eight key/value heads; the config declares two
> (`num_global_key_value_heads`). At 256K the 1.0.0 output was 10.10 GiB (8.2x); the corrected program prints 2.60 GiB
> (31.8x), one stored tensor on every layer; 5.20 GiB (15.9x) if two are. Which reading an engine implements is not in the
> config. The published 1.0.0 contains the error; the dated correction is [`ERRATA.md`](ERRATA.md).

## What is and isn't claimed

**Claimed.** The KV-cache payload that the two models' architectures *declare* in their `config.json` files, as
recorded in [`NOTICE`](NOTICE), and the weight footprints computed from a recorded parameter count, under the
assumptions listed in [`docs/algorithm.md`](docs/algorithm.md). The arithmetic is reproducible by anyone, offline, from the frozen configs.

**Not claimed.** No model was executed. These are theoretical floors, not runtime measurements: an engine also
allocates activations, padding and framework buffers, and how it stores shared `K=V` or a recurrent state is not in
the config. The article's "2 to 3 GB of overhead" is a reported range, not a figure this program derives. The Qwen
parameter count (27,781,427,952) and the 4.89 bits per weight of Q4_K_M are inputs recorded here, not derived from the
frozen configs. The Gemma 4 figures of 1.0.0 were wrong; see [`ERRATA.md`](ERRATA.md).

**Frozen.** The two files in `configs/` are copies of the upstream configs as the author retrieved them. Their SHA-256 digests are sealed;
the retrieval date (2026-08-14) is the author's record, since no upstream commit id was kept. `pytest -m network`
compares them with the current upstream `main`.

## Integrity

A single SHA-256 chain seals the program, its tests, the frozen configs, the declared numbers and the derived results
(nine files; `make_provenance.py`, the documents and the pictures are not in it):

```bash
python3 make_provenance.py --verify
```

Run it **before** the full replication: `run_all.py` rebuilds the seal from the files it finds. The current `chain_hash`
and the per-file digests are in [`output/hash-chain.md`](output/hash-chain.md). Full replication (recompute, assert,
reseal, verify the new seal):

```bash
pip install -r requirements.txt
python3 run_all.py
```

Reproduction contract, including what can and cannot be re-run: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Layout

```text
medidor.py                   the program (zero dependencies, single file)
run_all.py                   measure -> results.json -> tests -> provenance seal
make_provenance.py           build/verify the SHA-256 chain
configs/                     frozen upstream config.json files (the primary source)
data/published-numbers.json  the numbers the article publishes, with tolerances
tests/                       55 offline tests + 2 optional network checks against upstream
assets/brand/                the pictures of this page, drawn from output/results.json, and their 5 tests
assets/demo/                 the terminal recordings (vhs tapes and GIFs)
docs/algorithm.md            how the cache is computed, layer type by layer type, and its limits
docs/findings.md             what the two models show, including the Gemma 4 defect
docs/adr/                    architecture decision records
output/                      results.json, hash-chain.md, provenance.json
```

## Why the file is called `medidor.py`

*Medidor* is Portuguese for "meter" or "gauge". The article was published in Portuguese first and prints
`python3 medidor.py` in all five of its language editions, so the filename is fixed by what readers already have in
front of them. The program itself, its documentation and its output are in English.

## Author

**Carlos Ulisses Flores** — CTO & Chief Researcher, Codex Hash Research Laboratory;
MSc AI candidate, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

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

Cite the **concept DOI** above, [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274), which always
resolves to the latest version. Each release also receives its own versioned DOI; use one of those only when you need
to point at a specific version. Machine-readable metadata: [`CITATION.cff`](CITATION.cff) and
[`codemeta.json`](codemeta.json). How to contribute: [`CONTRIBUTING.md`](CONTRIBUTING.md); conduct:
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md); security: [`SECURITY.md`](SECURITY.md).

## License

Dual-licensed. Source code under **Apache-2.0** ([`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)); documentation
and declared data under **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). The vendored model configs
in `configs/` remain under their upstream terms; see [`NOTICE`](NOTICE).

## References

- [Qwen3.8-27B — model card and official configuration](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Gemma 4 26B A4B — model card and official configuration](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Ainslie et al., [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- Shazeer, [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)
- Yang et al., [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
- Gu & Dao, [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [llama.cpp — bits per weight for each quantization format](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
- [vLLM documentation on quantized KV cache](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
