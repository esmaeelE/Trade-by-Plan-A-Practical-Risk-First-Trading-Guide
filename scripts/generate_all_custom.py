#!/usr/bin/env python3
"""Regenerate custom generated diagrams.

This script regenerates custom (non-original) diagrams used by the book by
delegating to `generate_diagrams.py`.
Original/source images (`pat-*`, `sheet-*`, `strategy-*`, `candle-*`) and
`src/img/people/*` are not generated here.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
subprocess.check_call([sys.executable, str(ROOT / 'scripts/generate_diagrams.py')])
print('Custom diagram generation complete.')
