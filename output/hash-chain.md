# Provenance hash chain

**chain_hash:** `c575ac7932fb3d2e7c37c5ebad52b2a988f6997dad05f1cea4bb644caaf45213`

Recompute and compare with `python make_provenance.py --verify`.

## Hashed — the published numbers depend on these bytes

| File | SHA-256 |
|---|---|
| `configs/Qwen3.8-27B.config.json` | `191e0af232104ed8b65258cf3fb2b842e288008baca7633c11b82a1ac7203aab` |
| `configs/gemma-4-26B-A4B-it.config.json` | `ed0c1eb3633de771906e9ba004a44cc5635bcc06ee2062077c3d2e88a50707d3` |
| `data/published-numbers.json` | `64c718a2fee3099bc2a25b0f9050588cc288630f71703af002913bec0019f927` |
| `medidor.py` | `71f176db157b59c3d9235ff06fb7c2ca87c794a74761baf5658cd3dfa87d5d67` |
| `output/results.json` | `a878a1762158c017c4746f33105cb6968bdb74072b0b371e966059a27c3a3f49` |
| `run_all.py` | `f4f42e72e829a34dcb480dec5981302c1646a858c5ce4b1b779526ebc31334e8` |
| `tests/test_formula_properties.py` | `6e8ad820b58157fbdf52cc24cde09911ac1430d7828e4b9c5c8a80c3848c4aa2` |
| `tests/test_frozen_configs.py` | `0b5b2937daf93abfff587aa3d9148fdc774af29cbebd1a898271f5317fe6181f` |
| `tests/test_published_numbers.py` | `0d080b2bf637a757256fe8cd23ec3711bb82efb39d235985aacc25230b32344a` |

## Informational — NOT hashed

- Generated: 2026-12-22
- Python: 3.13.9 on Darwin arm64
- Documentation, `requirements.lock` and CI configuration are excluded so the
  chain survives machine and toolchain changes. What is sealed is the program,
  the frozen model configs, the published numbers and the derived results.
