#!/usr/bin/env python3
"""Pipeline completo em um comando: build + relatório + dados da demo."""

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
for script in ("build_dataset.py", "analyze.py", "render_report.py", "render_dashboard.py"):
    subprocess.run([sys.executable, str(RAIZ / "scripts" / script)], check=True)
print("pipeline reproduzido: metricas.json + DuckDB + relatório + docs/data.js")
