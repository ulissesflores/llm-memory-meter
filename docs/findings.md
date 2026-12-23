# Findings

The Qwen3.8-27B figures below are produced by `python3 run_all.py` from the frozen configs in
`configs/`, and asserted by `tests/test_published_numbers.py`; weights need a recorded parameter count, and the
corrected Gemma and capacity figures of sections 3 and 5 are computed by hand from the configs. Batch 1, BF16
cache unless stated otherwise.

## 1. The overestimate is not a rounding error — it is an order of magnitude

| Model | Architecture | Overestimate at 256K |
|---|---|---:|
| Qwen3.8-27B | 48 linear + 16 full attention, GQA 6x | **19.8x** |
| Gemma 4 26B A4B | 25 sliding (window 1024) + 5 full, shared K=V | **31.8x** (15.9x if two tensors are stored; v1.0.0 printed 8.2x, see section 3) |

The error is not constant: it *grows* with context, because the formula's overcounted
layers scale linearly while the model's real growth is confined to a minority of layers.

| Context | Qwen3.8-27B | Gemma 4 26B A4B |
|---:|---:|---:|
| 1K | 6.2x | 3.0x |
| 8K | 15.6x | 14.7x |
| 32K | 18.7x | 25.1x |
| 128K | 19.7x | 30.6x |
| 256K | 19.8x | 31.8x |

The Gemma column is the corrected output (one stored tensor on every layer); v1.0.0 printed 2.4x, 6.3x, 7.7x, 8.1x and 8.2x (section 3, [`ERRATA.md`](../ERRATA.md)). At 1K tokens the formula is merely wrong; at long context it is useless. This matters
because long context is exactly when someone reaches for a memory estimate.

## 2. Three quarters of Qwen3.8-27B never grows

Of its 64 layers, 48 are recurrent. Together they hold **0.14 GiB — constant**, whether
the conversation is 1,000 tokens or 1,000,000. The remaining 16 full-attention layers do
all the growing, at 4 KiB per token each: 64 KiB per token across the model.

That single fact carries most of the gap. The viral formula charges all 64 layers, at the
full width of 5120, the growth rate of the 16 layers of width 1024.

## 3. The gap differs by model, for different reasons — and the Gemma figure is wrong

Gemma 4's mechanism is different. Its sliding-window layers *do* cache per token — they simply stop at
1024 tokens. Past the window, 25 of its 30 layers are flat. Its config also sets `attention_k_eq_v`, read
here as one stored tensor instead of two.

> [!WARNING]
> **The 8.2x for Gemma 4 26B A4B in v1.0.0 did not follow from its own config; it is corrected here.** The config
> declares `num_global_key_value_heads` = 2 for the five global layers; 1.0.0 ignored it and charged them for
> `num_key_value_heads` = 8. At 256K with a 2-byte cache, one stored tensor on every layer gives 2.60 GiB
> against the formula's 82.5 GiB (31.8x); keeping two tensors on the global layers gives 5.10 GiB (16.2x);
> two everywhere, 5.20 GiB (15.9x); one tensor on the global layers only (the ComfyUI implementation), two on the sliding
> ones, 2.70 GiB (30.6x). Which reading an engine implements is not in the config. In every
> reading the overestimate is between 15.9x and 31.8x, so the "up to 20x" of the headline is not an upper bound
> for this model. The program now reads the field and prints 31.8x (one tensor on every layer, as it reads
> `attention_k_eq_v`); `data/published-numbers.json` carries the corrected values. The published 1.0.0 contains the
> error: [`ERRATA.md`](../ERRATA.md); [ADR 0003](adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) records why
> the sealed bytes were not edited in place.

The Qwen3.8-27B figures do not depend on this: they re-derive from the config by hand.

## 4. Real 4-bit quantization costs about 22% more than "4-bit"

| Format | Bytes/param | Qwen3.8-27B weights |
|---|---:|---:|
| BF16 | 2.0 | 51.75 GiB |
| INT8 | 1.0 | 25.87 GiB |
| 4-bit ideal | 0.5 | 12.94 GiB |
| **Q4_K_M (4.89 bpw)** | **0.61** | **15.82 GiB** |

The 2.88 GiB between ideal and real 4-bit is not a detail. On a 24 GB card it is most of
the margin that decides whether the model fits at all.

## 5. What would fit on a 24 GB card

A 24 GB card is 22.35 GiB. After the 2 to 3 GB of engine overhead the article reports (1.86 to 2.79 GiB)
and the 15.82 GiB of Q4_K_M weights, 3.74 to 4.67 GiB is left for cache and the recurrent state:

| Cache precision | Context that fits |
|---|---:|
| 16-bit | about 59,000 to 74,000 tokens |
| 8-bit | about 118,000 to 149,000 tokens |

The sealed `data/published-numbers.json` and the article carry a simpler scenario (5 GiB free, about
80,000 and 160,000 tokens) that treats the 24 GB card as 24 GiB. Halving the cache precision doubles the
conversation length. The article's practical
advice follows directly: **quantize the cache before shortening the conversation** — it
usually costs less quality than truncating context (the article's rule of thumb; this repository measures no
quality), and it buys twice the room.

The model's full 256K context would need more than the card has. A 1M context is an extrapolation (the
frozen config declares 262,144): 64.1 GiB of cache alone, about 80 GiB in total, a workstation-class number.

## 6. The name on the box understates the model

Qwen3.8-27B has **27,781,427,952** parameters — 2.89% more than "27B" suggests, worth
1.46 GiB at BF16. Model names round down. Memory does not.

## What would change these numbers

- **Upstream config revisions.** The frozen bytes are the ones measured on 2026-08-14.
  Run `python3 -m pytest -m network` to check whether either model's config has changed since.
- **Running the model.** Every figure here is a modeled payload under the assumptions of `docs/algorithm.md`, not a measurement. Actual inference
  costs more; how much more depends on the engine and is not derived in this repository.
- **A different quantization mix.** Q4_K_M is one format among many; `--bytes-cache` changes the
  cache precision, but the weight formats are the four the program lists.
