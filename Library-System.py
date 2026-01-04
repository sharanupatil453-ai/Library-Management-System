#!/usr/bin/env python
# coding: utf-8

# In[1]:


# library management system
# python mini project
# this program helps manage library books


# In[2]:


import json
from datetime import datetime


# In[3]:


# list to store all books
books = []


# In[4]:


# function to display all books
def display_all_books():
    print("\nLibrary Book List")

    if len(books) == 0:
        print("No books available in library")
        return

    count = 1
    for book in books:
        print(f"\n{count}. {book['title']}")
        print(f"   Book ID: {book['id']}")
        print(f"   Author: {book['author']}")
        print(f"   Category: {book['category']}")
        print(f"   Status: {book['status']}")
        print(f"   Last Issued: {book['last_issued']}")
        print("-" * 40)
        count += 1


# In[5]:


# function to search a book
def search_book():
    print("\nSearch Book")

    if len(books) == 0:
        print("No books to search")
        return

    search = input("Enter book title or ID: ").upper()
    found = False

    for book in books:
        if search in book['id'].upper() or search in book['title'].upper():
            found = True
            print(f"\nFound Book: {book['title']}")
            print(f"   Book ID: {book['id']}")
            print(f"   Author: {book['author']}")
            print(f"   Category: {book['category']}")
            print(f"   Status: {book['status']}")
            print(f"   Last Issued: {book['last_issued']}")

    if not found:
        print("No matching book found")


# In[6]:


# function to add a new book
def add_book():
    print("\nAdd New Book")

    book_id = input("Book ID (e.g. BK001): ").upper()

    for b in books:
        if b['id'] == book_id:
            print("Book ID already exists!")
            return

    title = input("Book Title: ")
    author = input("Author Name: ")
    category = input("Category: ")

    new_book = {
        'id': book_id,
        'title': title,
        'author': author,
        'category': category,
        'status': 'Available',
        'last_issued': 'Never'
    }

    books.append(new_book)
    print(f"\n'{title}' added successfully!")


# In[7]:


# function to issue a book
def issue_book():
    print("\nIssue Book")

    book_id = input("Enter Book ID: ").upper()

    for book in books:
        if book['id'] == book_id:
            if book['status'] == 'Issued':
                print("Book is already issued!")
                return

            now = datetime.now().strftime("%Y-%m-%d %H:%M")
            book['status'] = 'Issued'
            book['last_issued'] = now
            print(f"\nBook '{book['title']}' issued on {now}")
            return

    print("Book ID not found")


# In[9]:


# function to view today's issued books
def today_issued_books():
    print("\nToday's Issued Books")

    today = datetime.now().strftime("%Y-%m-%d")
    found = False

    for book in books:
        if book['last_issued'] != 'Never' and book['last_issued'].startswith(today):
            found = True
            print(f"{book['title']} | {book['author']} | Issued at {book['last_issued']}")

    if not found:
        print("No books issued today")


# In[11]:


# function to delete a book
def delete_book():
    print("\nDelete Book")

    book_id = input("Enter Book ID: ").upper()

    for book in books:
        if book['id'] == book_id:
            confirm = input(f"Delete '{book['title']}'? (yes/no): ").lower()
            if confirm == 'yes':
                books.remove(book)
                print("Book deleted successfully!")
            else:
                print("Deletion cancelled")
            return

    print("Book ID not found")


# In[12]:


# load data from file
def load_data():
    global books
    try:
        with open('library_data.json', 'r') as file:
            books = json.load(file)
        print("Library data loaded successfully!")
    except:
        books = []
        print("No previous data found. Starting fresh.")


# In[13]:


# save data to file
def save_data():
    with open('library_data.json', 'w') as file:
        json.dump(books, file, indent=4)
    print("Data saved successfully!")


# In[14]:


# menu
def show_menu():
    print("\n" + "="*50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add new book")
    print("2. View all books")
    print("3. Search book")
    print("4. Issue book")
    print("5. View today's issued books")
    print("6. Delete book")
    print("7. Save and Exit")
    print("="*50)


# In[15]:


# main program
print("Welcome to Library Management System")
print("="*50)

load_data()

while True:
    show_menu()

    try:
        choice = int(input("Enter your choice (1-7): "))

        if choice == 1:
            add_book()
        elif choice == 2:
            display_all_books()
        elif choice == 3:
            search_book()
        elif choice == 4:
            issue_book()
        elif choice == 5:
            today_issued_books()
        elif choice == 6:
            delete_book()
        elif choice == 7:
            save_data()
            print("\nThank you for using Library Management System!")
            break
        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")

print("Program Ended")


# In[ ]:




