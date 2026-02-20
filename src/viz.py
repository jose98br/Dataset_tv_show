from __future__ import annotations

from collections import Counter
from pathlib import Path


def save_basic_figures(rows: list[dict[str, object]], out_dir: Path) -> list[Path]:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Aviso: matplotlib no esta instalado. Se omite la generacion de figuras.")
        return []

    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    platform_counts = Counter()
    for row in rows:
        if row.get("netflix_flag") == 1:
            platform_counts["Netflix"] += 1
        if row.get("hulu_flag") == 1:
            platform_counts["Hulu"] += 1
        if row.get("prime_video_flag") == 1:
            platform_counts["Prime Video"] += 1
        if row.get("disney_plus_flag") == 1:
            platform_counts["Disney+"] += 1

    labels = list(platform_counts.keys())
    values = [platform_counts[k] for k in labels]
    plt.figure(figsize=(8, 4))
    plt.bar(labels, values)
    plt.title("Cantidad de titulos por plataforma")
    plt.xlabel("Plataforma")
    plt.ylabel("Numero de titulos")
    plt.tight_layout()
    p1 = out_dir / "fig_platform_counts.png"
    plt.savefig(p1, dpi=130)
    plt.close()
    outputs.append(p1)

    availability_counts = Counter(row.get("availability_type", "desconocido") for row in rows)
    labels2 = list(availability_counts.keys())
    values2 = [availability_counts[k] for k in labels2]
    plt.figure(figsize=(5, 5))
    plt.pie(values2, labels=labels2, autopct="%1.1f%%")
    plt.title("Titulos en una o multiples plataformas")
    plt.tight_layout()
    p2 = out_dir / "fig_availability_share.png"
    plt.savefig(p2, dpi=130)
    plt.close()
    outputs.append(p2)

    return outputs

