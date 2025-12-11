🚀 FastAPI Learning Project

This repository contains my personal journey learning FastAPI, building small experiments, testing features, and exploring best practices for modern API development.

📌 About the Project

The goal of this repo is to practice and understand:

Building APIs with FastAPI

Request/response models using Pydantic / SQLModel

Database integration with SQLite + SQLModel

CRUD operations

Dependency injection

Project structure for scalable FastAPI applications

It’s not a production app — it's a space where I learn, test ideas, and improve my backend development skills.

🧱 Technologies Used

FastAPI

Python 3.11+

SQLModel for ORM + Pydantic models

SQLite as a lightweight local database

Uvicorn for development server

📁 Project Structure
/project
 ├── main.py          # Application entrypoint
 ├── models.py        # SQLModel and Pydantic models
 ├── db.py            # Database engine + Session dependency
 ├── requirements.txt # Project dependencies
 └── README.md

▶️ How to Run the Project

Make sure you have FastAPI installed:

pip install fastapi uvicorn sqlmodel


Run the development server:

fastapi dev main.py


Or with uvicorn:

uvicorn main:app --reload


Open your browser at:

http://127.0.0.1:8000/docs

📚 What I’m Currently Learning

SQLModel tables & ORM relationships

Handling POST/GET requests

Clean architecture inside FastAPI

Validating data with Pydantic

Database sessions & dependency injection

🗂️ Updates

I frequently push small updates as I continue improving:

Added SQLModel database tables

Added db.py with session dependency

Updated models to support database integration

Added example CRUD operations

You can follow the progress here on GitHub.

🤝 Contributions

This repo is mainly for studying, but suggestions or improvements are always welcome!

⭐ Support

If you find something useful here, feel free to star ⭐ the repo — it helps a lot!
