# Honey · Explaining a playdate suggestion

Honey is a concept for helping dog owners arrange playdates. This small experiment ranks fictional profiles without collecting coordinates, contact details or real schedules.

Run `python match.py`. Bean likes walks and fetch. Fig shares both activities and differs by one energy level, scoring **0.90**. Pip matches Bean’s energy but shares only walks, scoring **0.70**. Bud has opted out and is absent.

Candidates need mutual opt-in, at least one shared time and a common play style. The ranking combines 60% Jaccard overlap and 40% energy similarity on a 1–5 scale. Each result includes the visible reasons for the suggestion.

The weights are illustrative. A suggestion cannot establish animal compatibility or safety. This is a deterministic prototype, separate from the website and mobile concept.

## Reproduce

Use Python 3.12 in a fresh virtual environment.
Run `python -m unittest -v` from the repository root. The demo and its tests run locally.
