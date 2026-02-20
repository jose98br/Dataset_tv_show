from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "tv_shows_raw.csv"
OUT_PATH = ROOT / "data" / "processed" / "tv_shows_clean.csv"
QC_PATH = ROOT / "data" / "processed" / "qc_report.txt"
FIGURES_DIR = ROOT / "data" / "processed" / "figures"

