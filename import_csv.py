import pandas as pd

from models import SessionLocal
from models import Netflix
from models import Base
from models import engine


Base.metadata.create_all(bind=engine)


df = pd.read_csv("netflix.csv")

# удаляем пустые значения
df = df.fillna("")

# создаем категорию
df["category"] = df["type"]


db = SessionLocal()

for _, row in df.iterrows():

    movie = Netflix(

        show_id=row["show_id"],

        type=row["type"],

        title=row["title"],

        rating=row["rating"],

        release_year=int(row["release_year"]),

        category=row["category"]
    )

    db.add(movie)

db.commit()

db.close()

print("Данные загружены")