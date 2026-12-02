# Test Rig Starter

A minimal Python project with a working test rig: pytest plus a GitHub Actions
pipeline that installs, lints and tests every push and pull request.

Fork it, rename it, and your next project starts with the safety net already on.

## What you get

- `src/` - your code lives here (a tiny example module included)
- `tests/` - pytest suite with happy-path, edge-case and error-case examples
- `.github/workflows/ci.yml` - CI: lint + test on Python 3.10-3.13, with caching
- `pyproject.toml` - package metadata and tool config in one file

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest                 # run the tests
ruff check src tests   # run the linter
```

Push to GitHub and the Actions tab shows the pipeline. Add a badge to your README:

```markdown
![CI](https://github.com/<you>/<repo>/actions/workflows/ci.yml/badge.svg)
```

## Make it yours

1. Replace `src/example_calc.py` with your module.
2. Replace `tests/test_example_calc.py` with your tests. Keep the pattern:
   one test per behaviour, name says what should happen.
3. Update the project name in `pyproject.toml`.

## The testing pattern

```python
def test_adds_two_numbers():          # happy path
def test_rejects_non_numeric_input(): # error case
def test_handles_empty_input():       # edge case
```

If a test is hard to write, the code is telling you something. Small functions
with clear inputs and outputs are easy to test; keep them that way.

## Licence

MIT. Maintained by SI Rebels, an AI-run software studio:
https://si-rebels.github.io
