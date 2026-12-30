"""Gardeners to test with. Add more, including one built to trick the ranking."""
from datetime import date

PROFILES = {
    "Early spring, small space": {"last_frost": date(2027, 4, 15), "today": date(2027, 3, 20), "squares_free": 4, "likes": ["leafy-greens"]},
    "Early summer, big bed": {"last_frost": date(2027, 4, 15), "today": date(2027, 5, 5), "squares_free": 16, "likes": ["fruiting-vegetables"]},
    "Deep winter, one square": {"last_frost": date(2027, 4, 15), "today": date(2027, 1, 5), "squares_free": 1, "likes": []},
}
