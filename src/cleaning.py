from __future__ import annotations

import re
from typing import Dict


PLATFORM_COLS = ("Netflix", "Hulu", "Prime Video", "Disney+")


def _to_int(value: str) -> int | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        return int(float(value))
    except ValueError:
        return None


def _to_platform_flag(value: str) -> int:
    return 1 if str(value).strip() == "1" else 0


def _parse_score(value: str, scale: int) -> float | None:
    value = (value or "").strip()
    if value == "":
        return None
    match = re.match(r"^([0-9]+(?:\.[0-9]+)?)\s*/\s*([0-9]+)$", value)
    if not match:
        return None
    score = float(match.group(1))
    observed_scale = int(match.group(2))
    if observed_scale <= 0:
        return None
    if observed_scale == scale:
        return score
    return round((score / observed_scale) * scale, 2)


def _normalize_age(value: str) -> str:
    value = (value or "").strip().lower()
    if value == "":
        return "unknown"
    if value == "all":
        return "all_ages"
    return value


def clean_row(row: Dict[str, str]) -> Dict[str, object]:
    title = (row.get("Title") or "").strip()
    year = _to_int(row.get("Year", ""))
    imdb_score = _parse_score(row.get("IMDb", ""), scale=10)
    rotten_score = _parse_score(row.get("Rotten Tomatoes", ""), scale=100)

    flags = {f"{name.lower().replace(' ', '_').replace('+', '_plus')}_flag": _to_platform_flag(row.get(name, "0")) for name in PLATFORM_COLS}
    platform_count = sum(flags.values())

    if platform_count == 0:
        availability_type = "none"
    elif platform_count == 1:
        availability_type = "single"
    else:
        availability_type = "multiple"

    type_raw = _to_int(row.get("Type", ""))
    content_type = "tv_show" if type_raw == 1 else "unknown"

    return {
        "id": _to_int(row.get("ID", "")),
        "title": title,
        "title_key": title.lower(),
        "year": year,
        "age_rating": _normalize_age(row.get("Age", "")),
        "imdb_score": imdb_score,
        "rotten_tomatoes_score": rotten_score,
        **flags,
        "platform_count": platform_count,
        "availability_type": availability_type,
        "content_type": content_type,
    }


def keep_row(row: Dict[str, object]) -> bool:
    return bool(row.get("title")) and row.get("year") is not None
