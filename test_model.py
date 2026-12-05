from pathlib import Path
import unittest
from model import MovieRecommender

class TestMovieRecommender(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = MovieRecommender(Path(__file__).resolve().parents[1] / 'data/demo_movies.csv')
    def test_five_recommendations(self):
        self.assertEqual(len(self.model.recommend('Orbit Rescue')), 5)
    def test_excludes_input(self):
        self.assertNotIn('Orbit Rescue', [x['title'] for x in self.model.recommend('Orbit Rescue')])
    def test_query_case(self):
        self.assertEqual(self.model.recommend(' orbit rescue '), self.model.recommend('Orbit Rescue'))
    def test_unknown_movie(self):
        with self.assertRaises(ValueError):
            self.model.recommend('Nonexistent Movie')
    def test_different_queries(self):
        self.assertNotEqual(self.model.recommend('Harbor Detective'), self.model.recommend('Orbit Rescue'))
    def test_sorted_scores(self):
        scores = [x['similarity'] for x in self.model.recommend('Orbit Rescue')]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertTrue(all(0 < score <= 1 for score in scores))
if __name__ == '__main__':
    unittest.main()
