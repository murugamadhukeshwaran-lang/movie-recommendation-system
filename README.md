# Movie Recommendation System

A content-based movie recommender using Python, TF-IDF, cosine similarity and Flask, with optional TMDB poster and rating enrichment.

> **Portfolio reconstruction (December 2026):** Based on the October 2025 academic team project report. The original runnable files and dataset were not recovered. The present implementation, interface and fictional demo data are newly reconstructed, not the original submission.

## Overview

The system converts movie titles, genres, keywords and overviews into TF-IDF vectors. When a user selects a title, cosine similarity ranks other movies. Up to five positive-scoring results are displayed, excluding the selected title. Unlike the report's serialized full similarity matrix, this reconstruction calculates similarities per query from in-memory vectors. It does not need a pickled model.

## Architecture

```mermaid
flowchart LR
    A[Movie metadata CSV] --> B[Clean and combine text]
    B --> C[TF-IDF vectors]
    D[Flask movie selection] --> E[Cosine similarity ranking]
    C --> E
    E --> F[Top 5 matching titles]
    F --> G[Optional TMDB enrichment]
    G --> H[Web interface]
```

## Local setup

Python 3.11 is recommended. From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser. Choose **Orbit Rescue** to test five related fictional movie recommendations. No API token is required for demo mode.

## Data and optional API integration

The included `data/demo_movies.csv` contains 11 fictional records solely for demonstration and tests. It is not the original Kaggle dataset. To use a properly licensed real dataset, create `data/movies.csv` with columns `title`, `genres`, `keywords`, `overview`, copy `.env.example` to `.env`, and set `MOVIES_CSV=data/movies.csv`. If desired, configure your own `TMDB_ACCESS_TOKEN` to enrich real titles with posters and ratings. TMDB is not queried in demo mode. Title-only matching can be ambiguous for remakes. Never commit credentials or unlicensed datasets.

## Validation

```powershell
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Six offline recommendation-engine unit tests passed in the reconstruction environment: five recommendations for the sample query, input exclusion, case-insensitive lookup, unknown title handling, different query outputs, and score ordering. Python syntax checks passed. The Flask browser workflow and live TMDB API have not yet been tested in that environment; local verification is required before claiming end-to-end validation.

## Limitations

This is an item-to-item content-based prototype, not a collaborative filtering or personalized user-history system. Similarity scores are not predicted ratings. The small fictional dataset cannot establish accuracy or real-world relevance. No measured precision/recall or latency claims are made.

## Academic attribution

Original team project: Movie Recommendation System, Machine Learning for Data Analytics, SRM Institute of Science and Technology, Vadapalani, October 2025. Original team: K. Muruga Madhukeshwaran, A. Siva Bala Kannan, S. Kathir Sakthivel. Faculty guidance: Dr. Theresa Cenate C F. This reconstruction is a subsequent portfolio version; individual contributions to the original project are not asserted. Confirm team/institution permission for public sharing before publishing any shared academic materials. The original report is deliberately excluded because it contains credentials and student identifiers.

This product uses the TMDB API but is not endorsed or certified by TMDB.
