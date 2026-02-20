from __future__ import annotations


def deduplicate_title_year(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    seen = set()
    out = []
    for row in rows:
        key = (row.get("title_key"), row.get("year"))
        if key in seen:
            continue
        seen.add(key)
        out.append(row)
    return out


def assert_required_columns(rows: list[dict[str, object]], required: list[str]) -> None:
    if not rows:
        raise ValueError("El dataset no tiene filas.")
    missing = [c for c in required if c not in rows[0]]
    if missing:
        raise ValueError(f"Faltan columnas requeridas: {missing}")

