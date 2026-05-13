from fastapi import FastAPI

from models import SessionLocal
from models import Netflix


app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Netflix API"
    }


@app.get("/movies")
def get_movies():

    db = SessionLocal()

    movies = db.query(Netflix).all()

    return movies


@app.get("/search")
def search_movies(
        title: str = "",
        category: str = ""
):

    db = SessionLocal()

    query = db.query(Netflix)

    if title:

        query = query.filter(
            Netflix.title.ilike(f"%{title}%")
        )

    if category:

        query = query.filter(
            Netflix.category == category
        )

    return query.all()
