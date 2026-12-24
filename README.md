# git-land demo project

A deliberately awkward little repository for trying out `git land`.

It holds two unrelated packages, on purpose:

- `pylib/` - `textkit`, a tiny Python text helper library (stdlib `unittest`).
- `nodelib/` - a tiny Node library (`node:test`, no npm dependencies).

CI lives in `.github/workflows/ci.yml`. Branches flow `develop` -> `staging` -> `main`.

## Running the checks locally

    cd pylib && python3 tools/lint.py && python3 -m unittest discover -s tests
    cd nodelib && node tools/lint.mjs && node --test
