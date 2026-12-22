<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. Scope of the claims, and what the seal covers

- Status: accepted
- Date: 2026-12-22

## Context

Version 1.0.0 is cited by DOI, and its provenance chain seals the program, its tests, the frozen configs, the declared
numbers and the results. An independent re-derivation of the Qwen3.8-27B cache figures from the frozen configs (without calling
the program's own functions) reproduced all of them; the weight and whole-footprint figures also need the
recorded parameter count and the 4.89 bits per weight of Q4_K_M. It also found four things the README and documents
said more strongly than the evidence allows, and one real defect in a sealed file:

1. The program reads `global_head_dim` of Gemma 4 but not `num_global_key_value_heads` (2), so the five global layers
   are charged for eight key/value heads. The published 8.2x for that model does not follow from its own config.
2. The README said the model "actually allocates" the computed amount. The program runs no model; the figures are the
   cache payload the declared architecture implies, under stated assumptions.
3. The "up to 20x" is a ratio of cache sizes. Added to the same Q4_K_M weights, the ratio of the whole footprint at 256K
   is 10.5x (and about 1.07x at 1K).
4. The upstream identity of the frozen configs is the author's record: digests are sealed, but no upstream commit id was
   kept.
5. `run_all.py` rewrites the seal before verifying it, so it cannot detect a change by itself; the standalone
   `make_provenance.py --verify` can.

## Decision

1. **Sealed files are not changed.** `medidor.py`, `run_all.py`, `tests/`, `configs/`, `data/` and `output/results.json`
   stay byte for byte as in 1.0.0, so the seal and the DOI still describe the same bytes. The Gemma defect
   needs a new version of the program, its numbers and its tests; until then the documents say so in plain words
   (`docs/findings.md`, section 3) and no picture shows the Gemma figure.
2. **Words are corrected where they are not sealed**: README, `docs/`, `REPRODUCIBILITY.md`. The headline says "KV
   cache"; the cache and the whole-footprint ratios are given side by side; "allocates" becomes "declares"; the frozen
   configs are described by what the repository holds (bytes and digests), not by a retrieval it cannot prove.
3. **Pictures are drawn from the sealed results** by `assets/brand/make_brand.py`, and `assets/brand/test_brand_numbers.py`
   recomputes the drawn numbers from the program and from the formula's definition.
4. **A corrected version is the next step**: read `num_global_key_value_heads`, record the K=V storage reading as an
   explicit assumption, validate the CLI inputs, and keep the 1.0.0 outputs as an archived, cited result.

## Alternatives considered

- **Patch `medidor.py` now and re-seal 1.0.0.** Rejected: the DOI and the article point at the sealed
  bytes; changing them rewrites what was cited.
- **Leave the 8.2x in the pictures.** Rejected: a number known not to follow from the config does not belong on a card.
- **Delete Gemma from the documents.** Rejected: the model is why the article exists; the honest state is "published
  figure under review", with the range the config supports.

## Consequences

- The text of this ADR below, and Context above, describe the state before the correction (historical). Update 2026-12-22: the correction was made on a branch after 1.0.0 (ERRATA.md); the seal changed with it
  (`e052b619…` -> new `chain_hash` in `output/hash-chain.md`). The 1.0.0 deposit on Zenodo stays as published.
- The README leads with the result that holds (Qwen3.8-27B, cache 19.8x, footprint 10.5x) and states the open defect.
- Anyone citing the Gemma 8.2x should cite it as a v1.0.0 output that the repository itself marks as under review.
- A reader can re-derive the corrected Gemma range from `configs/gemma-4-26B-A4B-it.config.json` in a few lines; the
  range depends on a storage assumption the config does not settle.
