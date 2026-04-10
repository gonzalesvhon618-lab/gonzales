class Book_vldg:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display_book_vldg(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print()

book1_vldg = Book_vldg("Python Programming", "John Smith", 2022)
book2_vldg = Book_vldg("Data Science Basics", "Jane Doe", 2021)
book3_vldg = Book_vldg("Web Development", "Mike Johnson", 2023)

book1_vldg.display_book_vldg()
book2_vldg.display_book_vldg()
book3_vldg.display_book_vldg()
