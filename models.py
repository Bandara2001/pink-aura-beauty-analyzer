# models.py
from sqlalchemy import Table, Column, Integer, String, MetaData, Text
from sqlalchemy import create_engine
from db import get_engine

metadata = MetaData()

foundations = Table(
    "foundations", metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("brand", String(100), nullable=False),
    Column("shade_name", String(100), nullable=False),
    Column("shade_code", String(50)),
    Column("rgb_value", String(50)),  # store as "R,G,B"
    Column("lab_value", String(50)),  # store as "L,a,b"
    Column("skin_category", String(20)),  # e.g., fair, medium, dark
    Column("undertone", String(20)),      # warm/cool/neutral
    Column("finish", String(20))          # matte, dewy, etc.
)

lipsticks = Table(
    "lipsticks", metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("brand", String(100), nullable=False),
    Column("color_name", String(100), nullable=False),
    Column("color_code", String(50)),
    Column("rgb_value", String(50)),   # "R,G,B"
    Column("category", String(50)),    # nude, pink, red, berry
    Column("skin_compatibility", String(100))  # comma separated
)

def create_all():
    engine = get_engine()
    metadata.create_all(engine)

if __name__ == "__main__":
    print("Creating tables...")
    create_all()
    print("Done.")
