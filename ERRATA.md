# Errata

## 2026-12-22 — version 1.0.0 (and its v1.0.0-rc1 deposit)

**English.** For Gemma 4 26B A4B, version 1.0.0 charged the five full-attention layers for eight key/value heads (`num_key_value_heads`), but the model's config declares two for them (`num_global_key_value_heads`). The program ignored that field. The Gemma 4 overestimate it printed was therefore wrong:

| Context | 1.0.0 (wrong) | corrected |
|---:|---:|---:|
| 1K | 2.4x | 3.0x |
| 8K | 6.3x | 14.7x |
| 32K | 7.7x | 25.1x |
| 128K | 8.1x | 30.6x |
| 256K | 8.2x (real cache 10.10 GiB) | 31.8x (2.60 GiB) |

The corrected figures read `attention_k_eq_v` as one stored tensor on every layer, as 1.0.0 did; if an engine stores two tensors everywhere, the overestimate is 15.9x at 256K; if it shares K=V only on the global layers (as the ComfyUI implementation of Gemma 4 does) and stores two tensors on the sliding ones, 2.70 GiB and 30.6x; the config does not say which an engine implements, so 31.8x is the reading with the smallest cache, not a measurement. In every reading the overestimate is between 15.9x and 31.8x, so "up to 20x" in the headline is not an upper bound for this model. The pictures in the README do not show the Gemma figure. Nothing about Qwen3.8-27B changes (19.8x cache, 10.5x footprint at 256K): its `results.json` entries and every figure are identical. The conclusion (the one-line formula overestimates by an order of magnitude) holds and is stronger for Gemma. The published 1.0.0 files carry the wrong Gemma figures in `output/results.json`, `data/published-numbers.json`, the test asserting them, `README.md` and `docs/findings.md` (the "under review" notes were added to the repository after the 1.0.0 tag, not in it); the 1.0.0 deposit on Zenodo is unchanged. The seal changed with the code (`e052b619…` -> see `output/hash-chain.md`).

**Português (BR).** Para o Gemma 4 26B A4B, a versão 1.0.0 cobrava as cinco camadas de atenção total por oito cabeças de chave/valor (`num_key_value_heads`), mas o config do modelo declara duas para elas (`num_global_key_value_heads`). O programa ignorava esse campo, então a superestimativa impressa para o Gemma 4 estava errada: 2,4x/6,3x/7,7x/8,1x/8,2x (1K a 256K) em vez de 3,0x/14,7x/25,1x/30,6x/31,8x (cache real em 256K: 10,10 GiB em vez de 2,60 GiB). Os números corrigidos leem `attention_k_eq_v` como um tensor guardado em toda camada, como a 1.0.0; se um motor guarda dois tensores em toda camada, são 15,9x em 256K; se compartilha K=V só nas camadas globais (como faz a implementação do ComfyUI) e guarda dois nas deslizantes, 2,70 GiB e 30,6x; o config não diz qual o motor implementa, então 31,8x é a leitura de menor cache, não uma medição. Em qualquer leitura a superestimativa fica entre 15,9x e 31,8x, então o "até 20x" da manchete não é teto para este modelo. As imagens do README não mostram a cifra do Gemma. Nada muda no Qwen3.8-27B (19,8x de cache, 10,5x da pegada em 256K). A conclusão (a fórmula de uma linha superestima em uma ordem de grandeza) se mantém e fica mais forte para o Gemma. A 1.0.0 publicada contém as cifras erradas do Gemma; o depósito 1.0.0 no Zenodo não foi alterado. O selo mudou junto com o código.
