# Good to plant now

A small recommender. It scores every crop for one gardener on one day, ranks them, and says why.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python main.py
    pytest

`crops.csv` is a slice of Poppy's real data. `window_start_weeks` is weeks from the last spring frost: -6 means six weeks before it, 2 means two weeks after. An empty end means no closing date is known.

## How the system works

(Yours. What does it look at, what counts most, and who won't it work well for?)

## My algorithm recipe

| What I look at | Points | Why |
|---|---|---|
| In its planting window today | | |
| In a category I asked for | | |
| Quick to harvest | | |
| Fits my free squares | | |

## Sample output

(Paste your terminal output here as text.)
