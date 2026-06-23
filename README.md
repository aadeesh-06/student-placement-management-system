# Student Placement Management System

A Django + SQL project for interview explanation.

## Features

- Add, view, update, delete students
- Add, view, update, delete companies
- Students can apply to companies
- Admin-style dashboard
- Eligible student filtering based on CGPA and arrears
- SQL report using JOIN and GROUP BY

## Main database tables

- Student
- Company
- Application

## Important SQL concepts shown

- Primary Key
- Foreign Key
- CRUD
- JOIN
- WHERE
- GROUP BY
- COUNT

## Run

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```
