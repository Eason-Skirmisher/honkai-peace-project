import json
import sys
import tkinter as tk
from tkinter import messagebox


class Student:
    def __init__(self, fullname, student_id=None):
        self.name = fullname
        self.student_id = student_id
        self.borrowed_books = []
        self.credit = 3

    def borrow_book(self, book):
        count = 0
        for _ in self.borrowed_books:
            count += 1
        if count < 7:
            self.borrowed_books.append(book)
            book.borrow_count += 1
            book.available = False
            return True
        return False

    def return_book(self, book):
        index = 0
        while index < len(self.borrowed_books):
            if self.borrowed_books[index] == book:
                del self.borrowed_books[index]
                book.available = True
                if book.waitlist:
                    next_student = book.waitlist.pop(0)
                    next_student.borrow_book(book)
                return True
            index += 1
        return False

    def lose_book(self):
        self.credit -= 1


class Book:
    book_id = 1

    def __init__(self, title, authors, year):
        self.id = Book.book_id
        Book.book_id += 1
        self.title = title
        self.authors = authors
        self.year = year
        self.available = True
        self.waitlist = []
        self.borrow_count = 0

    def __eq__(self, other):
        return self.id == other.id


class BookCount:
    def __init__(self, book, count):
        self.book = book
        self.count = count


class Library:
    def __init__(self):
        self.catalog = []
        self.students = []

    def add_book(self, book):
        self.catalog.append(book)

    def remove_book(self, book):
        index = 0
        while index < len(self.catalog):
            if self.catalog[index] == book:
                del self.catalog[index]
                break
            index += 1

    def search_books(self, title=None, authors=None, year=None):
        result = []
        for book in self.catalog:
            if (title and title in book.title) or \
                    (authors and authors in book.authors) or \
                    (year and year == book.year):
                result.append(book)
        return result

    def get_most_borrowed_books(self):
        book_counts = []
        for book in self.catalog:
            found = False
            index = 0
            while index < len(book_counts):
                if book_counts[index].book == book:
                    book_counts[index].count = book.borrow_count
                    found = True
                    break
                index += 1
            if not found:
                book_counts.append(BookCount(book, book.borrow_count))

        for i in range(len(book_counts)):
            for j in range(i + 1, len(book_counts)):
                if book_counts[i].count < book_counts[j].count:
                    book_counts[i], book_counts[j] = book_counts[j], book_counts[i]

        return [book_count.book for book_count in book_counts]


def load_books(library):
    try:
        with open('ressources/books.json', 'r', encoding='utf-8') as file:
            book_data = json.load(file)
        # 从嵌套结构中提取图书列表
        book_list = book_data.get("books", [])
    except Exception as e:
        messagebox.showerror("错误", f"加载图书数据时出错: {str(e)}")
        sys.exit(1)

    for data in book_list:
        if not all(key in data for key in ["title", "authors", "year"]):
            messagebox.showwarning("警告", f"无效数据格式: {data}")
            continue
        new_book = Book(
            title=data["title"],
            authors=data["authors"],
            year=data["year"]
        )
        library.add_book(new_book)


def load_students(library):
    try:
        with open('ressources/students.json', 'r', encoding='utf-8') as file:
            student_data = json.load(file)
        students_list = student_data.get("students", [])
    except FileNotFoundError:
        messagebox.showerror("错误", "students.json 未找到")
        return
    except json.JSONDecodeError:
        messagebox.showerror("错误", "students.json 文件格式错误")
    except Exception as e:
        messagebox.showerror("错误", f"加载学生数据时出错: {e}")
        return
    for data in students_list:
        if isinstance(data, dict):
            # 确保存在必要的字段
            if "fullName" not in data:
                messagebox.showwarning("警告", f"忽略无效的学生数据: {data}")
                continue
            # 创建学生实例
            new_student = Student(
                fullname=data["fullName"],
                student_id=data.get("username", None)  # 使用username作为student_id
            )
            new_student.credit = data.get("credit", 3)
            library.students.append(new_student)


def search_books_gui(library, text_widget):
    title = title_entry.get()
    authors = authors_entry.get()
    year = year_entry.get()
    if year:
        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("错误", "年份输入无效，请输入数字。")
            return
    result = library.search_books(title, authors, year)
    text_widget.delete(1.0, tk.END)
    if result:
        text_widget.insert(tk.END, "查询结果:\n")
        for book in result:
            status = "可借阅" if book.available else "已借出"
            text_widget.insert(tk.END, f"ID: {book.id}, 书名: {book.title}, 作者: {book.authors}, 出版年份: {book.year}, 状态: {status}\n")
    else:
        text_widget.insert(tk.END, "未找到相关图书。")


def borrow_book_gui(library, text_widget, student_id_entry):
    student_id = student_id_entry.get()
    student = next((s for s in library.students if s.student_id == student_id), None)
    if not student:
        messagebox.showerror("错误", "未找到该学生。")
        return
    book_id = book_id_entry.get()
    try:
        book_id = int(book_id)
    except ValueError:
        messagebox.showerror("错误", "图书 ID 输入无效，请输入数字。")
        return
    book = next((b for b in library.catalog if b.id == book_id), None)
    if not book:
        messagebox.showerror("错误", "未找到该图书。")
        return
    if student.borrow_book(book):
        messagebox.showinfo("成功", f"{student.name} 成功借阅了 {book.title}")
    else:
        messagebox.showerror("失败", f"{student.name} 借阅 {book.title} 失败，已达到借阅上限。")


def return_book_gui(library, text_widget):
    student_id = student_id_return_entry.get()
    student = next((s for s in library.students if s.student_id == student_id), None)
    if not student:
        messagebox.showerror("错误", "未找到该学生。")
        return
    book_id = book_id_return_entry.get()
    try:
        book_id = int(book_id)
    except ValueError:
        messagebox.showerror("错误", "图书 ID 输入无效，请输入数字。")
        return
    book = next((b for b in library.catalog if b.id == book_id), None)
    if not book:
        messagebox.showerror("错误", "未找到该图书。")
        return
    if student.return_book(book):
        messagebox.showinfo("成功", f"{student.name} 成功归还了 {book.title}")
    else:
        messagebox.showerror("失败", f"{student.name} 未借阅 {book.title}，无法归还。")


def get_most_borrowed_books_gui(library, text_widget):
    books = library.get_most_borrowed_books()
    text_widget.delete(1.0, tk.END)
    if books:
        text_widget.insert(tk.END, "最常借阅的图书:\n")
        for book in books:
            text_widget.insert(tk.END, f"ID: {book.id}, 书名: {book.title}, 作者: {book.authors}, 出版年份: {book.year}, 借阅次数: {book.borrow_count}\n")
    else:
        text_widget.insert(tk.END, "暂无借阅记录。")


# 创建主窗口
root = tk.Tk()
root.title("图书管理系统")

# 创建图书馆实例
library = Library()
load_books(library)
load_students(library)

# 查询图书部分
tk.Label(root, text="查询图书").grid(row=0, column=0, columnspan=2)
tk.Label(root, text="书名:").grid(row=1, column=0)
title_entry = tk.Entry(root)
title_entry.grid(row=1, column=1)
tk.Label(root, text="作者:").grid(row=2, column=0)
authors_entry = tk.Entry(root)
authors_entry.grid(row=2, column=1)
tk.Label(root, text="出版年份:").grid(row=3, column=0)
year_entry = tk.Entry(root)
year_entry.grid(row=3, column=1)
search_button = tk.Button(root, text="查询", command=lambda: search_books_gui(library, result_text))
search_button.grid(row=4, column=0, columnspan=2)

# 借阅图书部分
tk.Label(root, text="借阅图书").grid(row=5, column=0, columnspan=2)
tk.Label(root, text="学生 ID:").grid(row=6, column=0)
student_id_entry = tk.Entry(root)
student_id_entry.grid(row=6, column=1)
tk.Label(root, text="图书 ID:").grid(row=7, column=0)
book_id_entry = tk.Entry(root)
book_id_entry.grid(row=7, column=1)
borrow_button = tk.Button(root, text="借阅", command=lambda: borrow_book_gui(library, result_text, student_id_entry))
borrow_button.grid(row=8, column=0, columnspan=2)

# 归还图书部分
tk.Label(root, text="归还图书").grid(row=9, column=0, columnspan=2)
tk.Label(root, text="学生 ID:").grid(row=10, column=0)
student_id_return_entry = tk.Entry(root)
student_id_return_entry.grid(row=10, column=1)
tk.Label(root, text="图书 ID:").grid(row=11, column=0)
book_id_return_entry = tk.Entry(root)
book_id_return_entry.grid(row=11, column=1)
return_button = tk.Button(root, text="归还", command=lambda: return_book_gui(library, result_text))
return_button.grid(row=12, column=0, columnspan=2)

# 查看最常借阅图书部分
tk.Label(root, text="查看最常借阅的图书").grid(row=13, column=0, columnspan=2)
most_borrowed_button = tk.Button(root, text="查看", command=lambda: get_most_borrowed_books_gui(library, result_text))
most_borrowed_button.grid(row=14, column=0, columnspan=2)

# 结果显示部分
result_text = tk.Text(root, height=10, width=50)
result_text.grid(row=15, column=0, columnspan=2)

# 运行主循环
root.mainloop()