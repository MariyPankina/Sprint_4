import pytest
from main import BooksCollector


class TestBooksCollector():

    def test_add_new_book_add_one_book(self, collector):
        collector.add_new_book('It')
        assert collector.books_genre == {'It': ''}

    def test_set_book_genre_valid_genre_added(self, collector):
        collector.add_new_book('It')
        collector.set_book_genre('It', 'Ужасы')
        assert collector.books_genre == {'It': 'Ужасы'}

    @pytest.mark.parametrize('name', ['a', '1234567890123456789012345678901234567890'])
    def test_add_new_book_valid_length_added(self, collector,name):
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    @pytest.mark.parametrize('name', ['', '12345678901234567890123456789012345678901'])
    def test_add_new_book_invalid_length_not_added(self, collector,name):
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    def test_get_books_with_specific_genre_success(self, collector):
        collector.add_new_book('1001')
        collector.set_book_genre('1001', 'Фантастика')
        collector.add_new_book('Мулан')
        collector.set_book_genre('Мулан', 'Мультфильмы')
        assert '1001' in collector.get_books_with_specific_genre('Фантастика')
        assert 'Мулан' not in collector.get_books_with_specific_genre('Фантастика')

    def test_get_books_genre_return_dict(self, collector):
        collector.add_new_book('New')
        assert collector.get_books_genre() == {'New': ''}

    def test_get_books_for_children_excludes_adult_genres(self, collector):
        collector.add_new_book('Мир')
        collector.set_book_genre('Мир', 'Фантастика')
        collector.add_new_book('It')
        collector.set_book_genre('It', 'Ужасы')
        collector.add_new_book('Касл')
        collector.set_book_genre('Касл', 'Детективы')
        collector.add_new_book('Мулан')
        collector.set_book_genre('Мулан', 'Мультфильмы')
        collector.add_new_book('Ex')
        collector.set_book_genre('Ex', 'Комедии')
        children_books = collector.get_books_for_children()
        assert 'Мир' in children_books
        assert 'It' not in children_books
        assert 'Касл' not in children_books
        assert 'Мулан' in children_books
        assert 'Ex' in children_books

    def test_add_book_in_favorites_success(self, collector):
        collector.add_new_book('It')
        collector.add_book_in_favorites('It')
        assert 'It' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_success(self, collector):
        collector.add_new_book('Мулан')
        collector.add_book_in_favorites('Мулан')
        collector.delete_book_from_favorites('Мулан')
        assert 'Мулан' not in collector.get_list_of_favorites_books()

    def get_list_of_favorites_books(self, collector):
        collector.add_new_book('1')
        collector.add_book_in_favorites('1')
        favorites = collector.get_list_of_favorites_books()
        assert favorites[0] == '1'
        assert len(favorites) == 1

    def test_get_book_genre_success(self, collector):
        collector.add_new_book('It')
        collector.set_book_genre('It', 'Ужасы')
        assert collector.get_book_genre('It') == 'Ужасы'
    