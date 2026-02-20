from __future__ import annotations

from collections import Counter
from typing import Dict, List


def summarize_raw(rows: List[Dict[str, str]]) -> Dict[str, object]:
    missing_age = sum(1 for r in rows if (r.get("Age") or "").strip() == "")
    missing_imdb = sum(1 for r in rows if (r.get("IMDb") or "").strip() == "")
    missing_title = sum(1 for r in rows if (r.get("Title") or "").strip() == "")
    missing_year = sum(1 for r in rows if (r.get("Year") or "").strip() == "")

    return {
        "rows": len(rows),
        "missing_age": missing_age,
        "missing_imdb": missing_imdb,
        "missing_title": missing_title,
        "missing_year": missing_year,
    }


def summarize_clean(rows: List[Dict[str, object]]) -> Dict[str, object]:
    dup_keys = Counter((r["title_key"], r["year"]) for r in rows)
    duplicate_groups = sum(1 for c in dup_keys.values() if c > 1)
    missing_imdb = sum(1 for r in rows if r.get("imdb_score") is None)
    availability = Counter(r["availability_type"] for r in rows)

    return {
        "rows": len(rows),
        "missing_imdb_score": missing_imdb,
        "duplicate_title_year_groups": duplicate_groups,
        "single_platform_titles": availability.get("single", 0),
        "multiple_platform_titles": availability.get("multiple", 0),
        "none_platform_titles": availability.get("none", 0),
    }


def to_text(raw: Dict[str, object], clean: Dict[str, object]) -> str:
    lines = [
        "REPORTE DE CALIDAD (QC)",
        "",
        "DATOS ORIGINALES",
        f"- filas: {raw['rows']}",
        f"- faltantes en Age: {raw['missing_age']}",
        f"- faltantes en IMDb: {raw['missing_imdb']}",
        f"- faltantes en Title: {raw['missing_title']}",
        f"- faltantes en Year: {raw['missing_year']}",
        "",
        "DATOS LIMPIOS",
        f"- filas: {clean['rows']}",
        f"- faltantes en imdb_score: {clean['missing_imdb_score']}",
        f"- grupos duplicados title-year: {clean['duplicate_title_year_groups']}",
        f"- titulos en una sola plataforma: {clean['single_platform_titles']}",
        f"- titulos en multiples plataformas: {clean['multiple_platform_titles']}",
        f"- titulos en cero plataformas: {clean['none_platform_titles']}",
    ]
    return "\n".join(lines) + "\n"
