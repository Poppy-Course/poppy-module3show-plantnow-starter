"""Score one crop, then rank them all. Every score comes with its reasons."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# Your recipe. Change these numbers on purpose, and write down why.
WEIGHTS = {"in_window": 3.0, "likes": 2.0, "quick": 1.0, "fits": 1.0}


def load_crops(path=os.path.join(HERE, "crops.csv")):
    """Read the CSV. Numbers must come out as numbers; an empty window end becomes None."""
    raise NotImplementedError  # TODO


def weeks_from_frost(profile):
    """Weeks between the last frost and today. Negative means before it."""
    return (profile["today"] - profile["last_frost"]).days / 7


def score_crop(profile, crop, weights=WEIGHTS):
    """The scoring rule: one crop. Return (score, reasons), like (5.0, ["in its planting window (+3.0)", ...])."""
    raise NotImplementedError  # TODO


def recommend(profile, crops, k=5, weights=WEIGHTS):
    """The ranking rule: the whole list. Return the top k as (crop, score, reasons), best first.
    Break ties by name so the same input always gives the same answer."""
    raise NotImplementedError  # TODO
