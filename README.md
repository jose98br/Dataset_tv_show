# Proyecto EDA - Streaming TV Shows

## Objetivo
Realizar un EDA reproducible sobre un dataset de series en plataformas de streaming, aplicando limpieza, transformaciones y visualizaciones para extraer conclusiones claras en una presentación corta.

## Dataset
- Nombre: TV Shows on Netflix, Prime Video, Hulu and Disney+
- Fuente: Kaggle
- Link: https://www.kaggle.com/datasets/ruchi798/tv-shows-on-netflix-prime-video-hulu-and-disney
- Archivo usado: `data/raw/tv_shows_raw.csv`

## Preguntas del análisis
1. Que plataforma tiene más títulos?
2. Que porcentaje de títulos está en una sola plataforma vs varias?
3. Que plataforma tiene mejores valoraciones en general (porcentaje de títulos con IMDb >= 8 y nota media IMDb)?
4. Que plataforma tiene mayor porcentaje de títulos exclusivos?
5. Como evoluciona el número de títulos por año y plataforma desde 2000 hasta el año más reciente del dataset?

## Pipeline reproducible
El pipeline se ejecuta desde `main.py`:
1. Carga CSV original desde `data/raw/`
2. Limpia y normaliza campos (`src/cleaning.py`)
3. Crea features (`src/features.py`)
4. Exporta CSV limpio en `data/processed/`
5. Genera reporte QC (`src/qc.py`)
6. Genera figuras base (`src/viz.py`)

Comando:

```bash
cd project_demo
python3 main.py
```

## EDA en notebooks
El análisis se divide en dos notebooks para mantener orden:
- `notebooks/01_streaming_cleaning_demo.ipynb`: limpieza paso a paso + explicación + QC
- `notebooks/02_streaming_questions_analysis.ipynb`: preguntas, gráficos e insights

Además existe `notebooks/eda.ipynb` como notebook puente para seguir el orden de ejecución.

## Limpieza aplicada
- Estandarización de tipos en ratings:
  - `IMDb` de texto `x/10` a `float`
  - `Rotten Tomatoes` de texto `x/100` a `float`
- Normalización de categorias:
  - `Age`: `all -> all_ages`, vacío -> `unknown`
- Estandarización de plataformas a flags binarias
- Eliminación de filas inválidas (sin título o sin año)
- Deduplicación por clave lógica `title + year`
- Variables derivadas:
  - `platform_count`
  - `availability_type`
  - `decade`
  - `imdb_bucket`
  - `is_family_friendly`

## Hallazgos principales (evidencia)
1. Hay faltantes importantes en el dato original:
   - `Age`: 2127 filas faltantes
   - `IMDb`: 962 filas faltantes
2. La mayoría de títulos están en una sola plataforma; una parte menor se comparte en varias.
3. El dataset limpio queda listo para comparaciones por plataforma y análisis temporal por año.

## Estructura del proyecto

```text
project_demo/
  data/
    raw/
      tv_shows_raw.csv
    processed/
      tv_shows_clean.csv
      qc_report.txt
      figures/
  notebooks/
    eda.ipynb
    01_streaming_cleaning_demo.ipynb
    02_streaming_questions_analysis.ipynb
  src/
    config.py
    io.py
    cleaning.py
    features.py
    qc.py
    viz.py
    utils.py
  main.py
  requirements.txt
```

## Entorno y dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Reproducibilidad rápida

```bash
python3 main.py
jupyter notebook notebooks/eda.ipynb
```
