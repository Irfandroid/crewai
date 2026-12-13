# CrewAI crew

A researcher and a writer run sequential tasks over one local model endpoint.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py          # http://127.0.0.1:8798
pytest -q
```

## What it shows

- Two roles with separate goals and backstories.
- Sequential process: the writer receives the research as context.
- CrewAI pins openai<3, so this repo uses its own environment.
- Mock model keeps the run deterministic and offline.

## Result

| Metric | Value |
|---|---|
| Agents | researcher + writer |
| Process | sequential |
| Environment | separate venv |
| Run time | ~12s |

Part of [AI Portfolio Lab](https://github.com/Irfandroid/ai-portfolio-lab). MIT licensed.
