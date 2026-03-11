# Blog API (Django REST Framework)

This project is a Blog API built with Django REST Framework.

## Features

- User registration
- JWT authentication
- Create posts
- Comment on posts
- Owner-based permissions

## Installation

Clone repository:

git clone https://github.com/yourusername/blog-api.git

cd blog-api

Install dependencies:

pip install -r requirements.txt

Run migrations:

python manage.py migrate

Start server:

python manage.py runserver

## Docker Setup

Build container:

docker compose build

Run container:

docker compose up

Server will run at:

http://localhost:8000