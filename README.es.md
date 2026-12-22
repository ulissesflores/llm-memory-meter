<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="llm-memory-meter: en Qwen3.8-27B con contexto de 256K la fórmula de memoria que todos repiten predice 320 GiB de caché KV; el config del propio modelo dice 16,14 GiB, 19,8x menos." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**La fórmula de una línea que todos comparten para "cuánta memoria necesita este LLM" sobreestima hasta 20x la caché KV de un modelo híbrido de 2026. Este programa lee el `config.json` del propio modelo e imprime los dos números lado a lado.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21941274.svg)](https://doi.org/10.5281/zenodo.21941274)
[![License: Apache 2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/docs-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#inicio-rápido)
[![Tests: 60 passing](https://img.shields.io/badge/tests-60_passing-brightgreen.svg)](tests/)
[![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18546/badge)](https://www.bestpractices.dev/projects/18546)

</div>

> [!IMPORTANT]
> **Resultado.** En **Qwen3.8-27B**, con su contexto completo de 256K, la fórmula repetida predice **320 GiB** de caché
> KV. La arquitectura declarada del modelo implica **16,14 GiB**: **19,8x** de sobreestimación de la caché. Al sumar los
> mismos pesos Q4_K_M (15,82 GiB), la huella completa se sobreestima **10,5x**. La fórmula no es incorrecta, está
> *desactualizada*: describe la Atención multicabeza, que casi ningún modelo lanzado en 2026 usa ya de principio a fin.
>
> **Corregido aquí; la 1.0.0 publicada lleva el error.** La versión 1.0.0 imprimió 8,2x para Gemma 4 26B A4B porque cobraba las
> cinco capas globales del modelo por ocho cabezas de clave/valor, mientras su config declara dos (`num_global_key_value_heads`).
> En 256K el programa corregido imprime 31,8x (un tensor guardado en cada capa, como lee `attention_k_eq_v`); con dos tensores
> guardados serían 15,9x. Véase [`ERRATA.md`](ERRATA.md). Las imágenes de aquí no muestran la cifra de Gemma.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="19,8x, sobreestimación de la caché KV de Qwen3.8-27B con contexto de 256K; 16,14 GiB, la caché que declara su arquitectura, frente a 320 GiB; 10,5x, sobreestimación de la huella completa; 16 de 64 capas cuya caché crece con el contexto." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Este es el programa complementario del artículo
**[Cómo saber si un modelo de IA funciona en tu computadora — y por qué](https://ulissesflores.com/es/artigos/memoria-llm-local)**.
Los números que el artículo deriva de los configs congelados los calcula el código de este repositorio y los verifica su
conjunto de pruebas; uno de ellos (Gemma 4) estaba mal en la 1.0.0 y se corrige aquí, como se dijo arriba.

> Artículo original en portugués: [Como saber se um modelo de IA roda no seu computador — e por quê](https://ulissesflores.com/artigos/memoria-llm-local) ·
> también en [English](https://ulissesflores.com/en/artigos/memoria-llm-local) ·
> [italiano](https://ulissesflores.com/it/artigos/memoria-llm-local) ·
> [עברית](https://ulissesflores.com/he/artigos/memoria-llm-local)

![Terminal: la verificación de integridad y luego la tabla de caché de Qwen3.8-27B desde su config congelado](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: la verificación de integridad y luego la tabla de caché de Qwen3.8-27B desde su config congelado](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Cómo leer estos números

| Número | Qué es | Qué no es |
|---|---|---|
| 320 GiB | La fórmula repetida aplicada al pie de la letra: `batch x context x layers x hidden_size x 2 x bytes` | Un error de aritmética. Es exacta para la atención multicabeza pura en que `hidden_size` = cabezas x dimensión de la cabeza |
| 16,14 GiB | La **carga útil** de caché KV que implica la arquitectura declarada (tipos de capa, GQA, estado recurrente), lote 1, 2 bytes por elemento | Lo que un motor reserva. No se ejecuta ningún modelo; el motor añade activaciones, relleno y búferes |
| 19,8x | Razón de los dos números de caché en 256K | Razón de la memoria completa. Con pesos Q4_K_M en ambos lados, la razón es 10,5x en 256K y cerca de 1,07x en 1K |
| 0,14 GiB | El estado matricial recurrente de las 48 capas lineales, derivado de campos de configuración | Una medición o un estado completo: un estado de convolución, que el config sugiere, no se cuenta |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Qwen3.8-27B con contexto de 256K: caché KV de 320 GiB según la fórmula repetida frente a 16,14 GiB según la arquitectura declarada; con pesos Q4_K_M, 335,82 frente a 31,96 GiB." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Qué aporta

1. **Un modelo de caché para arquitecturas modernas.** Lee `layer_types` y calcula cada capa según lo que guarda: la
   atención completa crece siempre, la de ventana deslizante se detiene en la ventana, y la atención lineal (recurrente)
   mantiene un estado de tamaño constante. GQA y `K=V` compartido se aplican al ancho de clave/valor, donde la fórmula
   repetida usa `hidden_size`.
2. **Los dos números, nunca solo uno.** No se trata de publicar una cifra mejor, sino de mostrar la distancia entre la
   fórmula repetida y la arquitectura declarada, por modelo y por tamaño de contexto, para que el lector lo compruebe en
   lugar de confiar.
3. **Aserciones ejecutables.** Las cifras de Qwen3.8-27B están en [`data/published-numbers.json`](data/published-numbers.json)
   y la suite de pruebas las vuelve a calcular a partir de los configs congelados. Las imágenes de arriba se dibujan desde
   [`output/results.json`](output/results.json) y las comprueba [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py).

## De un vistazo

| | |
|---|---|
| **Entrada** | El `config.json` de cualquier modelo, del Hugging Face Hub o de un archivo local |
| **Salida** | Huella de los pesos por formato de cuantización, caché KV por tamaño de contexto, y la fórmula repetida al lado |
| **Dependencias** | Ninguna. Solo la biblioteca estándar de Python 3.11+ (`pytest` solo para ejecutar las pruebas) |
| **Red** | Opcional. `--repo` descarga un config; todo lo demás funciona sin conexión desde `configs/` |
| **Modelos tratados** | multicabeza, Grouped-Query, ventana deslizante, lineal/recurrente, `K=V` compartido e híbridos (límites en [`docs/algorithm.md`](docs/algorithm.md)) |
| **Qué no es** | Un perfilador de ejecución. Nunca carga ni ejecuta un modelo; véase [Qué se afirma y qué no](#qué-se-afirma-y-qué-no) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/llm-memory-meter.git
cd llm-memory-meter

# Cualquier modelo del Hugging Face Hub
python3 medidor.py --repo Qwen/Qwen3.8-27B

# O, sin red alguna: los dos modelos del artículo, desde los configs congelados
python3 medidor.py
```

Salida esperada para el ejemplo desarrollado:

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

El programa y su salida están en inglés (véase [Por qué el archivo se llama `medidor.py`](#por-qué-el-archivo-se-llama-medidorpy)).
Opciones útiles:

```bash
python3 medidor.py --repo <repo> --bytes-cache 1   # caché cuantizada a 8 bits: reduce a la mitad la parte que crece
python3 medidor.py --repo <repo> --batch 8         # 8 secuencias simultáneas: multiplica la caché por 8
python3 medidor.py configs/Qwen3.8-27B.config.json --params 27781427952
```

## Resultados

Qwen3.8-27B, lote 1, caché en BF16. "Total" son los pesos Q4_K_M (15,82 GiB) más la caché, un piso para saber si el
modelo cabe (la sobrecarga del motor va aparte).

| Contexto | Fórmula repetida | Caché declarada | Razón de la caché | Huella total |
|---:|---:|---:|---:|---:|
| 1K | 1,25 GiB | 0,20 GiB | 6,2x | 16,0 GiB |
| 8K | 10,00 GiB | 0,64 GiB | 15,6x | 16,5 GiB |
| 32K | 40,00 GiB | 2,14 GiB | 18,7x | 18,0 GiB |
| 128K | 160,00 GiB | 8,14 GiB | 19,7x | 24,0 GiB |
| 256K | 320,00 GiB | 16,14 GiB | 19,8x | 32,0 GiB |

**Por qué la distancia es tan grande en Qwen3.8-27B.** Se combinan tres correcciones. Solo 16 de sus 64 capas son de
atención completa; las otras 48 son recurrentes y guardan unos 0,14 GiB fijos, por larga que sea la conversación. La caché
tiene 1024 elementos de ancho (4 cabezas de clave/valor de 256), no `hidden_size` = 5120. Cuatro veces menos capas que
crecen, cinco veces más estrecha: el factor asintótico es 20. El mecanismo está en [`docs/algorithm.md`](docs/algorithm.md);
la lectura modelo por modelo, con el defecto de Gemma 4, en [`docs/findings.md`](docs/findings.md).

> [!WARNING]
> **Gemma 4 26B A4B.** La versión 1.0.0 cobraba las cinco capas globales por ocho cabezas de clave/valor; el config declara dos
> (`num_global_key_value_heads`). En 256K la salida de la 1.0.0 fue 10,10 GiB (8,2x); el programa corregido imprime 2,60 GiB
> (31,8x), un tensor guardado en cada capa; 5,20 GiB (15,9x) si son dos. Qué lectura implementa un motor no está en el
> config. La 1.0.0 publicada contiene el error; la corrección fechada es [`ERRATA.md`](ERRATA.md).

## Qué se afirma y qué no

**Se afirma.** La carga útil de caché KV que las arquitecturas de los dos modelos *declaran* en sus `config.json`, tal
como se registra en [`NOTICE`](NOTICE), y las huellas de los pesos calculadas a partir de un número de parámetros
registrado, bajo los supuestos de [`docs/algorithm.md`](docs/algorithm.md). La aritmética es reproducible por cualquiera, sin conexión, desde los configs
congelados.

**No se afirma.** No se ejecutó ningún modelo. Son límites inferiores teóricos, no mediciones de ejecución: un motor también reserva
activaciones, relleno y búferes, y cómo guarda `K=V` compartido o un estado recurrente no está en el config. Los "2 a 3 GB
de sobrecarga" del artículo son un rango reportado, no una cifra que este programa derive. El número de parámetros de
Qwen (27.781.427.952) y los 4,89 bits por peso de Q4_K_M son entradas registradas aquí, no derivadas de los configs
congelados. Las cifras de Gemma 4 de la 1.0.0 estaban mal; véase [`ERRATA.md`](ERRATA.md).

**Congelado.** Los dos archivos de `configs/` son copias de los configs de origen tal como el autor los obtuvo. Sus resúmenes SHA-256
están sellados; la fecha de obtención (2026-08-14) es el registro del autor, porque no se guardó ningún identificador de
commit del origen. `pytest -m network` los compara con el `main` actual del origen.

## Integridad

Una sola cadena SHA-256 sella el programa, las pruebas, los configs congelados, los números declarados y los resultados
derivados (nueve archivos; `make_provenance.py`, los documentos y las imágenes no están en ella):

```bash
python3 make_provenance.py --verify
```

Ejecútelo **antes** de la replicación completa: `run_all.py` rehace el sello a partir de los archivos que encuentra. El
`chain_hash` actual y los resúmenes por archivo están en [`output/hash-chain.md`](output/hash-chain.md). Replicación
completa (recalcular, comprobar las aserciones, rehacer el sello, verificar el sello nuevo):

```bash
pip install -r requirements.txt
python3 run_all.py
```

Contrato de reproducción, con lo que puede y lo que no puede rehacerse: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estructura

```text
medidor.py                   el programa (cero dependencias, un solo archivo)
run_all.py                   medir -> results.json -> pruebas -> sello de procedencia
make_provenance.py           construir/verificar la cadena SHA-256
configs/                     config.json originales congelados (la fuente primaria)
data/published-numbers.json  los números que publica el artículo, con tolerancias
tests/                       55 pruebas sin conexión + 2 comprobaciones opcionales de red contra el origen
assets/brand/                las imágenes de esta página, dibujadas desde output/results.json, y sus 5 pruebas
assets/demo/                 las grabaciones de terminal (guiones vhs y GIF)
docs/algorithm.md            cómo se calcula la caché, tipo de capa por tipo de capa, y sus límites
docs/findings.md             lo que muestran los dos modelos, incluido el defecto de Gemma 4
docs/adr/                    registros de decisiones de arquitectura
output/                      results.json, hash-chain.md, provenance.json
```

## Por qué el archivo se llama `medidor.py`

*Medidor* es "meter" o "gauge" en portugués. El artículo se publicó primero en portugués e imprime `python3 medidor.py` en
sus cinco versiones lingüísticas, así que el nombre del archivo lo fija lo que el lector ya tiene delante. El programa, su
documentación y su salida están en inglés.

## Autor

**Carlos Ulisses Flores** — CTO e investigador jefe, Codex Hash Research Laboratory;
candidato a MSc en IA, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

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

Cite el **DOI de concepto** de arriba, [10.5281/zenodo.21941274](https://doi.org/10.5281/zenodo.21941274), que siempre
resuelve a la versión más reciente. Cada release recibe también un DOI de versión; úselo solo cuando necesite señalar una
versión concreta. Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).
Cómo contribuir: [`CONTRIBUTING.es.md`](docs/community/CONTRIBUTING.es.md); conducta:
[`CODE_OF_CONDUCT.es.md`](docs/community/CODE_OF_CONDUCT.es.md); seguridad: [`SECURITY.md`](SECURITY.md) (en inglés).

## Licencia

Licencia doble. Código fuente bajo **Apache-2.0** ([`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)); documentación y
datos declarados bajo **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Los configs de modelos de
`configs/` siguen los términos de su origen; véase [`NOTICE`](NOTICE).

## Referencias

- [Qwen3.8-27B — ficha del modelo y configuración oficial](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Gemma 4 26B A4B — ficha del modelo y configuración oficial](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Ainslie et al., [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)
- Shazeer, [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)
- Yang et al., [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
- Gu & Dao, [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)
- [llama.cpp — bits por peso de cada formato de cuantización](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
- [Documentación de vLLM sobre caché KV cuantizada](https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/)
