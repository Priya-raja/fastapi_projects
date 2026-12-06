from fastapi import FastAPI
from database import create_tables
from routes import users, books

app = FastAPI(title="Books API with Authentication",
              description="A simple API for managing books and users with authentication.",
              version="1.0.0")


@app.on_event("startup")
def on_startup():
    create_tables()


app.include_router(users.router)
app.include_router(books.router)    

@app.get("/")
def home():
    return {"message": "Welcome to the Books API!"}