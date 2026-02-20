from __future__ import annotations


def _bucket_imdb(value: object) -> str:
    if value is None:
        return "sin_dato"
    score = float(value)
    if score < 6:
        return "bajo"
    if score < 8:
        return "medio"
    return "alto"


def _to_decade(year: object) -> int | None:
    if year is None:
        return None
    y = int(year)
    return (y // 10) * 10


def build_features(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    out = []
    for row in rows:
        age = str(row.get("age_rating", "")).lower()
        age_is_family = 1 if age in {"all_ages", "7+", "13+"} else 0

        new_row = {
            **row,
            "decade": _to_decade(row.get("year")),
            "imdb_bucket": _bucket_imdb(row.get("imdb_score")),
            "is_family_friendly": age_is_family,
        }
        out.append(new_row)
    return out

