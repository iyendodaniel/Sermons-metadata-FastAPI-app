# Sermons FastAPI App

A simple backend API for managing sermons in an audio library, built with FastAPI and PostgreSQL/MySQL. Supports full CRUD operations (Create, Read, Update, Delete) for sermons.

## Features
- Get all sermons – GET /sermons
- Get a single sermon by ID – GET /sermon/{id}
- Add a new sermon – POST /sermon
- Update an existing sermon – PUT /sermons/{id}
- Delete a sermon – DELETE /sermons/{id}

Each sermon includes:
- Title, Author, Series, Tags, Date, Duration
- Thumbnail URL & Audio URL
- Top played flag
- Created at timestamp

## Installation
1. Clone the repository

2. Create a virtual environment and activate it:
 - python -m venv venv
 - source venv/bin/activate  # On Linux/Mac
 - venv\Scripts\activate     # On Windows

3. Install dependencies:
pip install fastapi uvicorn pydantic   # Add your DB driver (psycopg2 for PostgreSQL or mysql-connector-python)

4. Set up your database (audiolib) and sermons table. Make sure your database.py has the correct connection details.

## Running the App
- Run: uvicorn main:app --reload
- Open your browser at http://127.0.0.1:8000/docs to view the FastAPI interactive docs.
- Test all routes (GET, POST, PUT, DELETE) directly from the docs.

| Method | Endpoint      | Description           |
| ------ | ------------- | --------------------- |
| GET    | /sermons      | Get all sermons       |
| GET    | /sermon/{id}  | Get a sermon by ID    |
| POST   | /sermon       | Add a new sermon      |
| PUT    | /sermons/{id} | Update a sermon by ID |
| DELETE | /sermons/{id} | Delete a sermon by ID |

## Notes
- All changes are saved to the database permanently.
- DELETE checks if a sermon exists before removing it to avoid errors.
- Works with any frontend that can consume a JSON API.


## License
This project is licensed for educational and personal use. You may fork or modify it freely for learning purposes.

---
Made by Iyendo Daniel Okeoghene