# NetPulse

A small in-memory FastAPI network device monitoring API.

## Start

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs.

## Test

```bash
python -m pytest -q
```

## In-memory behavior

Devices and alerts are stored only in memory. Restarting the FastAPI
server clears all registered devices and alerts.
