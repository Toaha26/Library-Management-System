# Library Management System

A beginner Django project that demonstrates CRUD operations (Create, Read, Update, Delete) on book records.

## Features

- Add a new book
- View all books in a table
- Edit a book's details
- Delete a book, with a confirmation page
- Validation that blocks future publication years
- Simple design with Bootstrap 5

## Built With

- Python 3.13
- Django 6.1.3
- SQLite
- HTML and Bootstrap 5

## How to Run (Windows CMD)

```
git clone https://github.com/Toaha26/Library-Management-System.git
cd Library-Management-System
py -m venv venv
venv\Scripts\activate
python -m pip install Django==6.1.3
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

To use the admin panel at http://127.0.0.1:8000/admin/, first create an account:

```
python manage.py createsuperuser
```

## Project Structure

| Path | Purpose |
|---|---|
| `config/` | Project settings and main URLs |
| `books/models.py` | The `Book` model |
| `books/forms.py` | The book form and validation |
| `books/views.py` | CRUD logic |
| `books/urls.py` | App URLs |
| `books/templates/books/` | HTML pages |

## CRUD Overview

| Operation | URL | View |
|---|---|---|
| Create | `/add/` | `book_create` |
| Read | `/` | `book_list` |
| Update | `/<id>/edit/` | `book_update` |
| Delete | `/<id>/delete/` | `book_delete` |
