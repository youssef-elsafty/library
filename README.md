# Library Management

[![tests](https://github.com/youssef-elsafty/library/actions/workflows/tests.yml/badge.svg)](https://github.com/youssef-elsafty/library/actions/workflows/tests.yml)

A library management web app built with Django, with an Arabic and English interface.

![Book list in Arabic with demo data](docs/books.png)

## Features

- Add, edit, search and delete books, with cover and author photos
- Book status: available, rental or sold
- Categories, with protection against deleting a category that still has books
- Dashboard with the book count and total value
- Notifications when a book is added
- Arabic / English language selection
- Registration and login

## Run it locally

```bash
git clone https://github.com/youssef-elsafty/library.git
cd library
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

export DEBUG=True             # Windows PowerShell: $env:DEBUG="True"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and choose a language.

## Tests

```bash
python manage.py test
```

## Built with

Python, Django, SQLite, AdminLTE, Bootstrap

## Author

**Youssef Elsafty**: [LinkedIn](https://www.linkedin.com/in/youssef-elsafty) · [GitHub](https://github.com/youssef-elsafty)
