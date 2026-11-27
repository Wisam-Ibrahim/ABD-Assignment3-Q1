from django.test import SimpleTestCase
from django.urls import reverse, resolve


class BlogURLTests(SimpleTestCase):
    def test_list(self):
        self.assertEqual(self.client.get('/blog/').status_code, 200)

    def test_year_is_int_not_slug(self):
        r = resolve('/blog/2026/')
        self.assertEqual(r.func.__name__, 'posts_by_year')
        self.assertEqual(r.kwargs, {'year': 2026})
        self.assertIn('2026', self.client.get('/blog/2026/').content.decode())

    def test_year_month(self):
        r = resolve('/blog/2026/11/')
        self.assertEqual(r.kwargs, {'year': 2026, 'month': 11})

    def test_slug(self):
        r = resolve('/blog/my-first-post/')
        self.assertEqual(r.func.__name__, 'post_detail')
        self.assertEqual(r.kwargs, {'slug': 'my-first-post'})
