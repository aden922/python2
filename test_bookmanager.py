import unittest
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        # test menambahkan buku
        book = Book("pemrograman", "andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        # test mengapus buku yang ada
        book = Book("basis data", "erlangga", 2021)
        self.book_manager.add_book(book)
    
        removed = self.book_manager.remove_book("basis data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    # lengkapi ini
    def test_remove_none_existing_book(self):
        # test menghapus buku yang tidak ada
        book = Book("jaringan komputer", "budi", 2019)
        self.book_manager.add_book(book)
        removed = self.book_manager.remove_book("algoritma")
        self.assertFalse(removed)  # harus False karena tidak ada judul "algoritma"
        self.assertEqual(1, self.book_manager.get_book_count())  # jumlah buku tetap

    def test_find_book_by_author(self):
        # test mencari buku berdasarkan author
        book1 = Book("python dasar", "joko", 2018)
        book2 = Book("java dasar", "joko", 2020)
        book3 = Book("c++ dasar", "rudi", 2019)

        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)

        result = self.book_manager.find_books_by_author("joko")
        self.assertEqual(len(result), 2)  # ada 2 buku oleh joko
        self.assertIn(book1, result)
        self.assertIn(book2, result)

    def test_get_all_book(self):
        # test mendapatkan semua buku
        book1 = Book("matematika", "andi", 2015)
        book2 = Book("fisika", "budi", 2016)

        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)

        all_books = self.book_manager.get_all_books()
        self.assertEqual(len(all_books), 2)
        self.assertIn(book1, all_books)
        self.assertIn(book2, all_books)

    def test_add_book2(self):
        # test menambahkan buku eror
        book = Book("pemrograman", "andi", 1990)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())
    
    def test_cont_title_case_insensitive_found(book_manager):
    #Gagal karena pencarian tidak peka huruf besar/kecil.
        assert book_manager.cont_title("dune")

    def test_cont_title_whitespace_handling(book_manager):
    # """Gagal karena pencarian 'Dune' dengan spasi seharusnya tetap mengembalikan True."""
         assert book_manager.cont_title(" Dune ")

if __name__ == '__main__':
    unittest.main()
