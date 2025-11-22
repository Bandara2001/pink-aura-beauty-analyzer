# recommender.py
import numpy as np
import pandas as pd
from db import get_engine
from sqlalchemy import select
from models import foundations, lipsticks
from skimage import color
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)

def parse_lab_string(s):
    # Expecting "L,a,b" or None
    try:
        parts = [float(x.strip()) for x in s.split(",")]
        return np.array(parts)
    except Exception:
        return None

def fetch_table(table):
    engine = get_engine()
    with engine.connect() as conn:
        rows = conn.execute(select(table)).mappings().all()
    return pd.DataFrame(rows)

def color_distance_lab(lab1, lab2):
    """Euclidean distance in LAB space"""
    lab1 = np.array(lab1)
    lab2 = np.array(lab2)
    return np.linalg.norm(lab1 - lab2)

def recommend_foundation(skin_lab, skin_tone=None, undertone=None, top_n=5):
    """
    skin_lab: array-like [L,a,b] or "L,a,b" string
    optionally filter by skin_tone and undertone
    Returns top_n foundation records (dicts) sorted by LAB distance
    """
    if isinstance(skin_lab, str):
        skin_lab = parse_lab_string(skin_lab)
    if skin_lab is None:
        raise ValueError("skin_lab must be provided as L,a,b or array")

    df = fetch_table(foundations)
    # parse lab column
    df["lab_arr"] = df["lab_value"].apply(lambda x: parse_lab_string(x))
    df = df.dropna(subset=["lab_arr"]).copy()

    if skin_tone:
        df = df[df["skin_category"].str.lower() == skin_tone.lower()]

    if undertone:
        df = df[df["undertone"].str.lower() == undertone.lower()]

    df["distance"] = df["lab_arr"].apply(lambda lab: color_distance_lab(skin_lab, lab))

    df = df.sort_values("distance").head(top_n)
    return df.drop(columns=["lab_arr"]).to_dict(orient="records")

def recommend_lipstick(skin_tone=None, undertone=None, top_n=10):
    """
    A rule-based selection:
      - warm undertone -> prefer coral, peach, orange, warm reds
      - cool undertone -> prefer mauve, berry, blue-based reds
      - neutral -> balanced selection
    This function returns a mixture from categories and filters by skin_compatibility where possible.
    """
    df = fetch_table(lipsticks)

    # scoring rules
    def score_row(row):
        score = 0
        cat = (row.get("category") or "").lower()
        compat = (row.get("skin_compatibility") or "").lower()
        if undertone:
            u = undertone.lower()
            if u == "warm":
                if cat in ("coral","peach","orange","warm red","red"):
                    score += 3
                if "warm" in compat:
                    score += 1
            elif u == "cool":
                if cat in ("berry","mauve","blue red","plum"):
                    score += 3
                if "cool" in compat:
                    score += 1
            else: # neutral
                score += 1
        # skin tone compatibility a bit more granular
        if skin_tone and row.get("skin_compatibility"):
            # e.g., "fair,medium"
            if skin_tone.lower() in row["skin_compatibility"].lower():
                score += 1
        # add small boost for common categories
        if cat in ("nude","pink","red","berry"):
            score += 0.5
        return score

    df["score"] = df.apply(score_row, axis=1)
    df = df.sort_values("score", ascending=False).head(top_n)
    return df.to_dict(orient="records")

def get_recommendations(skin_data):
    """
    skin_data can have:
      - skin_lab (string "L,a,b" or list)
      - skin_tone (fair/medium/dark)
      - undertone (warm/cool/neutral)
    returns dict {foundations: [...], lipsticks: [...]}
    """
    skin_lab = skin_data.get("skin_lab") or skin_data.get("lab")
    skin_tone = skin_data.get("skin_tone")
    undertone = skin_data.get("undertone")
    foundations = []
    if skin_lab:
        foundations = recommend_foundation(skin_lab=skin_lab, skin_tone=skin_tone, undertone=undertone, top_n=5)
    else:
        # if no lab, at least filter by tone/undertone
        engine = get_engine()
        from sqlalchemy import select
        df = fetch_table(foundations)
        if skin_tone:
            df = df[df["skin_category"].str.lower() == skin_tone.lower()]
        if undertone:
            df = df[df["undertone"].str.lower() == undertone.lower()]
        foundations = df.head(5).to_dict(orient="records")

    lipsticks = recommend_lipstick(skin_tone=skin_tone, undertone=undertone, top_n=10)
    return {"foundations": foundations, "lipsticks": lipsticks}
