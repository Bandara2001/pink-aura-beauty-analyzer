# load_data.py
import json
import os
import pandas as pd
from db import get_engine
from models import foundations, lipsticks, metadata

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "products.json")

def load():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    engine = get_engine()
    with engine.connect() as conn:
        # Insert foundations
        if "foundations" in data:
            for item in data["foundations"]:
                stmt = foundations.insert().values(
                    brand=item.get("brand"),
                    shade_name=item.get("shade_name"),
                    shade_code=item.get("shade_code"),
                    rgb_value=item.get("rgb_value"),
                    lab_value=item.get("lab_value"),
                    skin_category=item.get("skin_category"),
                    undertone=item.get("undertone"),
                    finish=item.get("finish")
                )
                conn.execute(stmt)

        # Insert lipsticks
        if "lipsticks" in data:
            for item in data["lipsticks"]:
                stmt = lipsticks.insert().values(
                    brand=item.get("brand"),
                    color_name=item.get("color_name"),
                    color_code=item.get("color_code"),
                    rgb_value=item.get("rgb_value"),
                    category=item.get("category"),
                    skin_compatibility=item.get("skin_compatibility")
                )
                conn.execute(stmt)
        conn.commit()
    print("Data loaded successfully.")

if __name__ == "__main__":
    load()
