"""Content-based recommendation engine reconstructed from the October 2025 report."""
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, csv_path):
        df = pd.read_csv(csv_path)
        required = ['title', 'genres', 'keywords', 'overview']
        missing = set(required) - set(df.columns)
        if missing:
            raise ValueError(f'Missing columns: {sorted(missing)}')
        df = df[required].fillna('').astype(str)
        df['title'] = df['title'].str.strip()
        df = df[df['title'].ne('')].copy()
        df['key'] = df['title'].str.casefold()
        self.movies = df.drop_duplicates('key').reset_index(drop=True)
        if len(self.movies) < 2:
            raise ValueError('Provide at least two distinct movie titles.')
        text = self.movies[required].agg(' '.join, axis=1)
        self.vectors = TfidfVectorizer(stop_words='english').fit_transform(text)
        self.index = {key: i for i, key in enumerate(self.movies['key'])}

    @property
    def titles(self):
        return self.movies['title'].tolist()

    def recommend(self, title, limit=5):
        key = title.strip().casefold()
        if key not in self.index:
            raise ValueError('Movie not found in the dataset.')
        i = self.index[key]
        scores = cosine_similarity(self.vectors[i], self.vectors).ravel()
        order = sorted((j for j in range(len(scores)) if j != i),
                       key=lambda j: (-scores[j], self.movies.iloc[j]['key']))
        return [{'title': self.movies.iloc[j]['title'], 'similarity': round(float(scores[j]), 4)}
                for j in order[:limit] if scores[j] > 0]
