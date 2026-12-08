# Django in Web Design

A learning-focused Django web application for creating and managing blog posts and users.

## Features

- Create, view, update, and delete posts
- List all posts
- View posts by a specific user
- List application users
- Django admin integration
- SQLite database
- Server-rendered HTML templates

## Tech Stack

- Python
- Django
- SQLite
- HTML

## Project Structure

```text
django-in-webdesign/
├── manage.py
├── db.sqlite3
├── myapp/
│   ├── migrations/
│   ├── templates/myapp/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── myproject/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Django 6.1 or newer
- Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/umukunzidavid/django-in-webdesign.git
cd django-in-webdesign
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

3. Install Django:

```bash
pip install django
```

4. Apply database migrations:

```bash
python manage.py migrate
```

5. Create an administrator account:

```bash
python manage.py createsuperuser
```

6. Start the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Available Routes

| Route | Description |
|---|---|
| `/` | Welcome page |
| `/posts/` | All posts |
| `/posts/<id>/` | Post details |
| `/users/` | All users |
| `/users/<id>/posts/` | Posts created by a user |
| `/users/<id>/posts/add/` | Create a post for a user |
| `/posts/<id>/update/` | Update a post |
| `/posts/<id>/delete/` | Delete a post |
| `/admin/` | Django administration interface |

## Database Models

### `Profile`

Stores optional profile information for an existing Django user:

- Bio
- Location
- Birth date
- Related Django `User`

### `Post`

Stores a blog post:

- Author
- Title
- Content
- Creation date

Posts are automatically ordered by their newest creation date.

## Development

Run Django system checks:

```bash
python manage.py check
```

Run tests:

```bash
python manage.py test
```

Create migrations after model changes:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Security

The current settings use development-only configuration and `DEBUG=True`. Before deploying:

- Replace the secret key with an environment variable
- Set `DEBUG=False`
- Configure `ALLOWED_HOSTS`
- Use a production-ready database
- Configure static files
- Enable HTTPS

## Contributing

1. Fork the repository.
2. Create a feature branch:

```bash
git checkout -b feature/your-feature
```

3. Commit your changes.
4. Push the branch.
5. Open a pull request.

## License

No license has been added to this repository yet.
