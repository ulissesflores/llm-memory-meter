# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the program that computes them.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from ``output/results.json``. This test recomputes
them from the frozen configs with ``medidor`` and, for the shared formula, from its definition,
and compares them with ``facts.json`` and with the text of the generated images.

How to run
----------
``python -m pytest`` from the repository root (``assets/brand`` is in ``testpaths``).

Status
------
Presentation checks; the program itself is locked by ``tests/``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/llm-memory-meter
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402

import medidor  # noqa: E402

GIB = 2**30
CONTEXT = 262144


def _arch(name: str) -> dict:
    config = json.loads((ROOT / "configs" / f"{name}.config.json").read_text(encoding="utf-8"))
    return medidor.architecture(config)


def test_facts_come_from_the_program() -> None:
    """The picture numbers equal what ``medidor`` computes for the frozen configs."""
    f = make_brand.measure()
    arch = _arch("Qwen3.8-27B")
    real = medidor.real_cache_bytes(arch, CONTEXT, 1, 2) / GIB
    viral = medidor.viral_formula_bytes(arch, CONTEXT, 1, 2) / GIB
    assert f["qwen_real"] == real
    assert f["qwen_viral"] == viral
    assert abs(f["qwen_x"] - viral / real) < 1e-9
    weights = 27781427952 * 4.89 / 8 / GIB
    assert abs(f["weights"] - weights) < 1e-9
    assert abs(f["total_x"] - (viral + weights) / (real + weights)) < 1e-9


def test_shared_formula_from_its_definition() -> None:
    """The formula is ``batch x context x layers x hidden x 2 x bytes`` taken literally."""
    f = make_brand.measure()
    a = _arch("Qwen3.8-27B")
    assert f["qwen_viral"] == a["layers"] * CONTEXT * a["hidden"] * 2 * 2 / GIB == 320.0


def test_layer_counts() -> None:
    """Sixteen of the sixty-four layers are full attention."""
    f = make_brand.measure()
    a = _arch("Qwen3.8-27B")
    assert (f["full_layers"], f["layers"]) == (a["layer_counts"]["full_attention"], a["layers"])


def test_committed_facts_are_current() -> None:
    """``facts.json`` was regenerated after the last change of the results."""
    assert json.loads((HERE / "facts.json").read_text(encoding="utf-8")) == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Each language version prints the headline numbers in its own number format."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for shown in (
                make_brand.fmt(f["qwen_x"], lang, 1) + "x",
                make_brand.fmt(f["qwen_real"], lang, 2),
                make_brand.fmt(f["total_x"], lang, 1) + "x",
                f"{f['full_layers']}/{f['layers']}",
            ):
                assert shown in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for key in ("qwen_viral", "qwen_real", "total_viral", "total_real"):
                assert make_brand.fmt(f[key], lang, 2) in chart
