## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python make_provenance.py --verify`
- [ ] `python run_all.py`
- [ ] `python medidor.py`
- [ ] `ruff format --check . && ruff check .`
- [ ] `interrogate -vv -f 100 medidor.py run_all.py make_provenance.py`
- [ ] I did not edit a frozen file (`configs/*.json`, `data/*.json`, `output/`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] New functionality has a test in `tests/`, added in this pull request
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
