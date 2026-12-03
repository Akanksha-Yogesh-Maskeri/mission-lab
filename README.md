# mission-lab

Flight dynamics and mission design portfolio in Python and Orekit.
Each module has code, tests, a derivation, a validation table and a write-up.

## Set up

```
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS or Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install git+https://gitlab.orekit.org/orekit/orekit-data.git
python -m pip install -e .
python scripts/check_setup.py
python -m pytest
```

## Layout

| Folder | Contents |
|---|---|
| `src/missionlab/` | Library code |
| `tests/` | Automatic tests |
| `scripts/` | Runnable examples |
| `config/` | Input files |
| `notes/` | Derivations |
| `case_studies/` | Case studies |
| `site/` | Website pages and figures |
