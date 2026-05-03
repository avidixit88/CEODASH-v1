# NextCure Intelligence System

Iteration 0.1 prototype for the Week 1 Market Positioning Layer.

## Scope

- Premium Streamlit shell
- One-button START ANALYSIS workflow
- Mock NXTC vs XBI vs QQQ performance view
- Mock peer momentum table
- CEO-readable executive readout
- Modular architecture prepared for real market-data engines

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Next iteration

Wire real data sources into `data/market_data.py`, then replace `engines/prototype_runner.py` mock calls with real orchestration.
