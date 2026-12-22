<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado pelo interesse. Este é um repositório de pesquisa cujos números publicados são selados, então algumas regras diferem das de um projeto comum.

## Preparação

```bash
python run_all.py   # standard library only; pytest is the one extra dependency
pip install ruff interrogate   # only for the lint step of the gate
```

## Verificações obrigatórias

Após cada alteração, todas as verificações a seguir devem passar (são as mesmas que o CI executa):

```bash
python make_provenance.py --verify && \
python run_all.py && \
python medidor.py && \
ruff format --check . && ruff check . && \
interrogate -vv -f 100 medidor.py run_all.py make_provenance.py
```

## Regras

1. **Todo número publicado é verificado por um teste.** Se um número mudar, mude o teste e explique o motivo no pull request. Funcionalidade nova (um script, uma verificação, uma configuração) vem com um teste em `tests/`, adicionado no mesmo pull request; o CI roda a suíte em todo pull request.
2. **Nunca edite um arquivo congelado.** Congelados: `configs/*.json`, `data/*.json`, `output/`. Publique qualquer correção em uma errata datada ou em uma nova versão, sem alterar o original.
3. **Confira o selo antes e depois da sua mudança** com `python make_provenance.py --verify`. Arquivos sob o selo: 9, registrados em `output/provenance.json`. Sob o selo: `configs/*.json`, `data/*.json`. Congelados só por esta regra, então uma alteração ali não faria a verificação falhar: `output/` (arquivos selados: 1 de 3); `.github/` e os arquivos da comunidade ficam fora dele; se um arquivo selado precisar mudar, diga isso no pull request, pois isso exige um selo novo e uma versão nova.
4. **Nenhum dado privado.** Nenhum caminho pessoal, token ou e-mail privado; a exceção são só os metadados públicos do autor.
5. **Decisões vão em um ADR** (`docs/adr/`), numerado e datado, nunca reescrito.

## Contribuições bem-vindas

Um comando da documentação que falha; uma verificação de integridade que falha numa cópia sem alterações; um número publicado que não confere com a saída; um problema de dependência; uma divergência científica ou editorial, como issue pública.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam ao `main` só por um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição é licenciada sob Apache-2.0 para o código e CC-BY-4.0 para texto e dados, como indicado em `NOTICE`.

## Segurança

Relate vulnerabilidades em particular; veja `SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
