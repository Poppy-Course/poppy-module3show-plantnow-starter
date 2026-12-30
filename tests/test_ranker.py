import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ranker import load_crops, recommend, score_crop

ME = {"last_frost": date(2027, 4, 15), "today": date(2027, 3, 20), "squares_free": 4, "likes": []}


def crop(name, start, end, days=50, squares=1):
    return {"id": name, "name": name, "category": "roots", "season": "cool", "days": days, "squares": squares,
            "plant_as": "seed", "window_start_weeks": start, "window_end_weeks": end}


def test_numbers_load_as_numbers():
    crops = load_crops()
    assert len(crops) > 20
    assert isinstance(crops[0]["days"], int)
    assert any(c["window_end_weeks"] is None for c in crops)


def test_in_window_beats_out_of_window():
    top = recommend(ME, [crop("late", 2, 4), crop("now", -6, -2)], k=1)
    assert top[0][0]["name"] == "now"


def test_every_point_has_a_reason():
    score, reasons = score_crop(ME, crop("now", -6, -2))
    assert score > 0 and reasons


def test_ties_break_by_name():
    names = [c["name"] for c, _, _ in recommend(ME, [crop("b", -6, -2), crop("a", -6, -2)])]
    assert names == ["a", "b"]
