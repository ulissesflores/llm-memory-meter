<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="llm-memory-meter: no Qwen3.8-27B com contexto de 256K a fórmula de memória que todos repetem prevê 320 GiB de cache KV; o config do próprio modelo diz 16,14 GiB, 19,8x menos." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**A fórmula de uma linha que todo mundo repete para "de quanta memória este LLM precisa" superestima em até 20x o cache KV de um modelo híbrido de 2026. Este programa lê o `config.json` do próprio modelo e imprime os dois números lado a lado.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21941274.svg)](https://doi.org/10.5281/zenodo.21941274)
[![License: Apache 2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#início-rápido)
[![Tests: 60 passing](https://img.shields.io/badge/tests-60_passing-brightgreen.svg)](tests/)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18546/badge)](https://www.bestpractices.dev/projects/18546)

</div>

> [!IMPORTANT]
> **Resultado.** No **Qwen3.8-27B**, com o contexto inteiro de 256K, a fórmula repetida prevê **320 GiB** de cache KV.
> A arquitetura declarada do modelo implica **16,14 GiB**: **19,8x** de superestimativa do cache. Ao somar os mesmos
> pesos Q4_K_M (15,82 GiB), a pegada inteira é superestimada **10,5x**. A fórmula não está errada, está *desatualizada*:
> descreve a atenção multicabeça, que quase nenhum modelo lançado em 2026 ainda usa do começo ao fim.
>
> **Corrigido aqui; a 1.0.0 publicada carrega o erro.** A versão 1.0.0 imprimiu 8,2x para o Gemma 4 26B A4B porque cobrava as
> cinco camadas globais do modelo por oito cabeças de chave/valor, enquanto o config declara duas (`num_global_key_value_heads`).
> Em 256K o programa corrigido imprime 31,8x (um tensor guardado em toda camada, como lê `attention_k_eq_v`); com dois tensores
> guardados seriam 15,9x. Veja [`ERRATA.md`](ERRATA.md). As imagens aqui não mostram a cifra do Gemma.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="19,8x, superestimativa do cache KV do Qwen3.8-27B com contexto de 256K; 16,14 GiB, o cache que a arquitetura declara, contra 320 GiB; 10,5x, superestimativa da pegada inteira; 16 de 64 camadas cujo cache cresce com o contexto." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Este é o programa que acompanha o artigo
**[Como saber se um modelo de IA roda no seu computador — e por quê](https://ulissesflores.com/artigos/memoria-llm-local)**.
Os números que o artigo deriva dos configs congelados são calculados pelo código deste repositório e verificados pela suíte
de testes; um deles (Gemma 4) estava errado na 1.0.0 e foi corrigido aqui, como dito acima.

> Também em [English](https://ulissesflores.com/en/artigos/memoria-llm-local) ·
> [español](https://ulissesflores.com/es/artigos/memoria-llm-local) ·
> [italiano](https://ulissesflores.com/it/artigos/memoria-llm-local) ·
> [עברית](https://ulissesflores.com/he/artigos/memoria-llm-local)

![Terminal: a verificação de integridade e depois a tabela de cache do Qwen3.8-27B a partir do config congelado](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: a verificação de integridade e depois a tabela de cache do Qwen3.8-27B a partir do config congelado](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Como ler estes números

| Número | O que é | O que não é |
|---|---|---|
| 320 GiB | A fórmula repetida aplicada ao pé da letra: `batch x context x layers x hidden_size x 2 x bytes` | Erro de aritmética. Ela é exata para atenção multicabeça pura em que `hidden_size` = cabeças x dimensão da cabeça |
| 16,14 GiB | A **carga útil** de cache KV que a arquitetura declarada implica (tipos de camada, GQA, estado recorrente), lote 1, 2 bytes por elemento | O que um motor aloca. Nenhum modelo é executado; o motor soma ativações, preenchimento e buffers |
| 19,8x | Razão dos dois números de cache em 256K | Razão da memória inteira. Com pesos Q4_K_M nos dois lados, a razão é 10,5x em 256K e cerca de 1,07x em 1K |
| 0,14 GiB | O estado matricial recorrente das 48 camadas lineares, derivado de campos de configuração | Uma medição ou um estado completo: um estado de convolução, que o config sugere, não é contado |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Qwen3.8-27B com contexto de 256K: cache KV de 320 GiB pela fórmula repetida contra 16,14 GiB pela arquitetura declarada; com pesos Q4_K_M, 335,82 contra 31,96 GiB." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Contribuições

1. **Um modelo de cache para arquiteturas modernas.** Lê `layer_types` e calcula cada camada pelo que ela guarda: a
   atenção completa cresce sempre, a de janela deslizante para na janela, e a atenção linear (recorrente) mantém um estado de
   tamanho constante. GQA e `K=V` compartilhado são aplicados à largura de chave/valor, onde a fórmula repetida usa
   `hidden_size`.
2. **Os dois números, nunca só um.** O ponto não é publicar uma cifra melhor, é mostrar a distância entre a fórmula
   repetida e a arquitetura declarada, por modelo e por tamanho de contexto, para que o leitor confira em vez de confiar.
3. **Asserções executáveis.** As cifras do Qwen3.8-27B estão em [`data/published-numbers.json`](data/published-numbers.json)
   e são rederivadas pela suíte de testes a partir dos configs congelados. As imagens acima são geradas a partir de
   [`output/results.json`](output/results.json) e conferidas por [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py).

## Em resumo

| | |
|---|---|
| **Entrada** | O `config.json` de qualquer modelo, do Hugging Face Hub ou de um arquivo local |
| **Saída** | Pegada dos pesos por formato de quantização, cache KV por tamanho de contexto, e a fórmula repetida ao lado |
| **Dependências** | Nenhuma. Só a biblioteca padrão do Python 3.11+ (`pytest` só para rodar os testes) |
| **Rede** | Opcional. `--repo` baixa um config; todo o resto roda offline a partir de `configs/` |
| **Modelos tratados** | multicabeça, Grouped-Query, janela deslizante, linear/recorrente, `K=V` compartilhado e híbridos (limites em [`docs/algorithm.md`](docs/algorithm.md)) |
| **O que não é** | Um perfilador de execução. Nunca carrega nem executa um modelo; veja [O que é e o que não é afirmado](#o-que-é-e-o-que-não-é-afirmado) |

## Início rápido

```bash
git clone https://github.com/ulissesflores/llm-memory-meter.git
cd llm-memory-meter

# Qualquer modelo do Hugging Face Hub
python3 medidor.py --repo Qwen/Qwen3.8-27B

# Ou, sem rede nenhuma: os dois modelos do artigo, a partir dos configs congelados
python3 medidor.py
```

Saída esperada para o exemplo trabalhado:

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

O programa e a sua saída ficam em inglês (veja [Por que o arquivo se chama `medidor.py`](#por-que-o-arquivo-se-chama-medidorpy)).
Opções úteis:

```bash
python3 medidor.py --repo <repo> --bytes-cache 1   # cache quantizado em 8 bits: reduz à metade a parte que cresce
python3 medidor.py --repo <repo> --batch 8         # 8 sequências simultâneas: multiplica o cache por 8
python3 medidor.py configs/Qwen3.8-27B.config.json --params 27781427952
```

## Resultados

Qwen3.8-27B, lote 1, cache em BF16. "Total" é a soma dos pesos Q4_K_M (15,82 GiB) com o cache, um piso para saber se o modelo
cabe (a sobrecarga do motor vem por cima).

| Contexto | Fórmula repetida | Cache declarado | Razão do cache | Pegada total |
|---:|---:|---:|---:|---:|
| 1K | 1,25 GiB | 0,20 GiB | 6,2x | 16,0 GiB |
| 8K | 10,00 GiB | 0,64 GiB | 15,6x | 16,5 GiB |
| 32K | 40,00 GiB | 2,14 GiB | 18,7x | 18,0 GiB |
| 128K | 160,00 GiB | 8,14 GiB | 19,7x | 24,0 GiB |
| 256K | 320,00 GiB | 16,14 GiB | 19,8x | 32,0 GiB |

**Por que a distância é tão grande no Qwen3.8-27B.** Três correções se combinam. Só 16 das 64 camadas são de atenção completa;
as outras 48 são recorrentes e guardam fixos 0,14 GiB, por mais longa que seja a conversa. O cache tem 1024 elementos de
largura (4 cabeças de chave/valor de 256), não `hidden_size` = 5120. Quatro vezes menos camadas que crescem, cinco vezes
mais estreito: o fator assintótico é 20. O mecanismo está em [`docs/algorithm.md`](docs/algorithm.md); a leitura modelo a
modelo, com o defeito do Gemma 4, está em [`docs/findings.md`](docs/findings.md).

> [!WARNING]
> **Gemma 4 26B A4B.** A versão 1.0.0 cobrava as cinco camadas globais por oito cabeças de chave/valor; o config declara duas
> (`num_global_key_value_heads`). Em 256K a saída da 1.0.0 era 10,10 GiB (8,2x); o programa corrigido imprime 2,60 GiB
> (31,8x), um tensor guardado em toda camada; 5,20 GiB (15,9x) se forem dois. Qual leitura um motor implementa não está no
> config. A 1.0.0 publicada contém o erro; a correção datada é [`ERRATA.md`](ERRATA.md).

## O que é e o que não é afirmado

**Afirmado.** A carga útil do cache KV que as arquiteturas dos dois modelos *declaram* nos seus `config.json`, como
registrado em [`NOTICE`](NOTICE), e as pegadas dos pesos calculadas a partir de um número de parâmetros registrado, sob
as premissas listadas em [`docs/algorithm.md`](docs/algorithm.md). A aritmética é reproduzível por qualquer pessoa, offline, a partir dos configs
congelados.

**Não afirmado.** Nenhum modelo foi executado. São pisos teóricos, não medições de execução: um motor também aloca
ativações, preenchimento e buffers, e como ele guarda `K=V` compartilhado ou um estado recorrente não está no config. Os
"2 a 3 GB de sobrecarga" do artigo são uma faixa relatada, não uma cifra que este programa derive. O número de parâmetros
do Qwen (27.781.427.952) e os 4,89 bits por peso do Q4_K_M são entradas registradas aqui, não derivadas dos configs
congelados. As cifras do Gemma 4 da 1.0.0 estavam erradas; veja [`ERRATA.md`](ERRATA.md).

**Congelado.** Os dois arquivos em `configs/` são cópias dos configs de origem como o autor os obteve. Os resumos SHA-256 estão
selados; a data de obtenção (2026-08-14) é o registro do autor, pois nenhum identificador de commit da origem foi
guardado. `pytest -m network` os compara com o `main` atual da origem.

## Integridade

Uma única cadeia SHA-256 sela o programa, os testes, os configs congelados, os números declarados e os resultados
derivados (nove arquivos; `make_provenance.py`, os documentos e as imagens não estão nela):

```bash
python3 make_provenance.py --verify
```

Rode-o **antes** da replicação completa: `run_all.py` refaz o selo a partir dos arquivos que encontra. O `chain_hash`
atual e os resumos por arquivo estão em [`output/hash-chain.md`](output/hash-chain.md). Replicação completa (recalcular,
verificar as asserções, refazer o selo, verificar o selo novo):

```bash
pip install -r requirements.txt
python3 run_all.py
```

Contrato de reprodução, com o que pode e o que não pode ser refeito: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estrutura

```text
medidor.py                   o programa (zero dependências, arquivo único)
run_all.py                   medir -> results.json -> testes -> selo de proveniência
make_provenance.py           montar/verificar a cadeia SHA-256
configs/                     config.json originais congelados (a fonte primária)
data/published-numbers.json  os números que o artigo publica, com tolerâncias
tests/                       55 testes offline + 2 verificações opcionais de rede contra a origem
assets/brand/                as imagens desta página, desenhadas de output/results.json, e seus 5 testes
assets/demo/                 as gravações de terminal (roteiros vhs e GIFs)
docs/algorithm.md            como o cache é calculado, tipo de camada por tipo de camada, e seus limites
docs/findings.md             o que os dois modelos mostram, incluindo o defeito do Gemma 4
docs/adr/                    registros de decisão de arquitetura
output/                      results.json, hash-chain.md, provenance.json
```

## Por que o arquivo se chama `medidor.py`

*Medidor* é o equivalente português de "meter" ou "gauge". O artigo foi publicado primeiro em português e imprime `python3 medidor.py`
nas suas cinco edições de idioma, então o nome do arquivo é fixado pelo que o leitor já tem diante dos olhos. O programa,
a documentação e a saída estão em inglês.

## Autor

**Carlos Ulisses Flores** — CTO e Pesquisador-Chefe, Codex Hash Research Laboratory;
candidato a MSc em IA, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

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

Cite o **DOI de conceito** acima, [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274), que sempre resolve
para a versão mais recente. Cada release recebe também um DOI de versão; use um deles só quando precisar apontar uma
versão específica. Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).
Como contribuir: [`CONTRIBUTING.pt-BR.md`](docs/community/CONTRIBUTING.pt-BR.md); conduta:
[`CODE_OF_CONDUCT.pt-BR.md`](docs/community/CODE_OF_CONDUCT.pt-BR.md); segurança: [`SECURITY.md`](SECURITY.md) (em inglês).

## Licença

Licença dupla. Código-fonte sob **Apache-2.0** ([`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)); documentação e dados
declarados sob **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Os configs de modelo em `configs/`
seguem os termos da origem; veja [`NOTICE`](NOTICE).

## Referências

- [Qwen3.8-27B — ficha do modelo e configuração oficial](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Gemma 4 26B A4B — ficha do modelo e configuração oficial](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Ainslie et al., [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- Shazeer, [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)
- Yang et al., [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
- Gu & Dao, [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [llama.cpp — bits por peso de cada formato de quantização](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
- [Documentação do vLLM sobre cache KV quantizado](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
