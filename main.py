from __future__ import annotations

from src.cleaning import clean_row, keep_row
from pathlib import Path

from src.config import FIGURES_DIR, OUT_PATH, QC_PATH, RAW_PATH, ROOT
from src.features import build_features
from src.io import load_csv, save_csv
from src.qc import summarize_clean, summarize_raw, to_text
from src.utils import assert_required_columns, deduplicate_title_year
from src.viz import save_basic_figures


def main() -> None:
    raw_rows = load_csv(RAW_PATH)

    cleaned_rows = [clean_row(r) for r in raw_rows]
    cleaned_rows = [r for r in cleaned_rows if keep_row(r)]
    cleaned_rows = deduplicate_title_year(cleaned_rows)

    assert_required_columns(cleaned_rows, ["title", "year", "imdb_score", "availability_type"])

    final_rows = build_features(cleaned_rows)
    save_csv(OUT_PATH, final_rows)

    raw_summary = summarize_raw(raw_rows)
    clean_summary = summarize_clean(final_rows)
    report = to_text(raw_summary, clean_summary)
    QC_PATH.parent.mkdir(parents=True, exist_ok=True)
    QC_PATH.write_text(report, encoding="utf-8")

    figure_paths = save_basic_figures(final_rows, FIGURES_DIR)

    def _rel(path: Path) -> str:
        try:
            return str(path.relative_to(ROOT))
        except ValueError:
            return str(path)

    print("Pipeline completado.")
    print(f"- CSV limpio: {_rel(OUT_PATH)}")
    print(f"- Reporte QC: {_rel(QC_PATH)}")
    if figure_paths:
        print("- Figuras generadas:")
        for path in figure_paths:
            print(f"  - {_rel(path)}")


if __name__ == "__main__":
    main()
