"""Local Flask demo. Optional TMDB enrichment uses an environment token."""
import os
from pathlib import Path
import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from model import MovieRecommender

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')

def enrich(title):
    token = os.getenv('TMDB_ACCESS_TOKEN', '').strip()
    if not token:
        return {}
    try:
        response = requests.get('https://api.themoviedb.org/3/search/movie',
            params={'query': title}, headers={'Authorization': f'Bearer {token}'}, timeout=4)
        response.raise_for_status()
        matches = response.json().get('results', [])
        movie = next((m for m in matches if m.get('title', '').casefold() == title.casefold()), None)
        if not movie:
            return {}
        path = movie.get('poster_path')
        return {'poster': f'https://image.tmdb.org/t/p/w500{path}' if path else None,
                'rating': movie.get('vote_average')}
    except (requests.RequestException, ValueError, TypeError):
        return {}

def create_app(csv_path=None):
    app = Flask(__name__)
    path = Path(csv_path or os.getenv('MOVIES_CSV', str(ROOT / 'data' / 'demo_movies.csv')))
    engine = MovieRecommender(path)
    demo = path.resolve() == (ROOT / 'data' / 'demo_movies.csv').resolve()

    @app.get('/')
    def home():
        return render_template('index.html', titles=sorted(engine.titles), demo=demo)

    @app.post('/recommend')
    def recommend():
        title = request.form.get('movie_name', '')
        try:
            results = engine.recommend(title)
        except ValueError as exc:
            return jsonify({'error': str(exc)}), 400
        if not demo:
            for item in results:
                item.update(enrich(item['title']))
        return jsonify(results)
    return app

if __name__ == '__main__':
    create_app().run(host='127.0.0.1', port=5000, debug=False)
