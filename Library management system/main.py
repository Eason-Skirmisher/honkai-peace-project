import json
class student:
    def __init__(self,name):
        self.name = name
        self.borrowed_books = []
        self.credict = 3 
        pass
    
class book:
    def __init__(self,title,authors,year):
        self.title = title
        self.aughors = authors
        self.year = year
        self.book_situation = True
        self.waiting_list = []
        pass
    
class Library:
    def __init__(self):
        pass
    