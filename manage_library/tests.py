from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Book, Category


class LibraryTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('librarian', password='test-only')
        self.category = Category.objects.create(name='Novels')
        self.book = Book.objects.create(
            name_book='The Days', name_author='Taha Hussein', price='100.00',
            retal_price_day='5.00', status='available', category=self.category,
        )
        # The language must be chosen before any other page opens.
        self.client.get(reverse('set_language_and_redirect', args=['en']))

    def test_first_visit_asks_for_a_language(self):
        response = self.client_class().get('/en/login/')
        self.assertRedirects(response, reverse('select_language'))

    def test_pages_require_login(self):
        for name, args in (('index', []), ('books', []), ('update', [self.book.id]), ('delete', [self.book.id])):
            with self.subTest(page=name):
                response = self.client.get(reverse(name, args=args))
                self.assertEqual(response.status_code, 302)
                self.assertIn('/login/', response.url)

    def test_search_by_author(self):
        self.client.force_login(self.user)
        self.client.get(reverse('set_language_and_redirect', args=['en']))
        found = self.client.get(reverse('books'), {'q': 'taha'})
        self.assertEqual([b.id for b in found.context['books']], [self.book.id])
        self.assertFalse(list(self.client.get(reverse('books'), {'q': 'zzz'}).context['books']))

    def test_category_with_books_cannot_be_deleted(self):
        self.client.force_login(self.user)
        self.client.get(reverse('set_language_and_redirect', args=['en']))
        self.client.post(reverse('delete_category', args=[self.category.id]))
        self.assertTrue(Category.objects.filter(id=self.category.id).exists())

    def test_delete_book_needs_post(self):
        self.client.force_login(self.user)
        self.client.get(reverse('set_language_and_redirect', args=['en']))
        url = reverse('delete', args=[self.book.id])
        self.client.get(url)
        self.assertTrue(Book.objects.exists())
        self.client.post(url)
        self.assertFalse(Book.objects.exists())
