"""Transparent preferences for a fictional dog playdate directory."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Dog:
    name: str
    energy: int
    times: frozenset[str]
    styles: frozenset[str]
    opted_in: bool = True


def suggest(target, pool):
    results = []
    for dog in pool:
        times = target.times & dog.times
        shared = target.styles & dog.styles
        if not (target.opted_in and dog.opted_in and times and shared) or dog == target:
            continue
        overlap = len(shared) / len(target.styles | dog.styles)
        score = 0.6 * overlap + 0.4 * (1 - abs(target.energy - dog.energy) / 4)
        results.append((round(score, 3), dog.name, sorted(times), sorted(shared)))
    return sorted(results, key=lambda r: (-r[0], r[1]))


if __name__ == '__main__':
    target = Dog('Bean', 3, frozenset(['morning']), frozenset(['walk', 'fetch']))
    pool = [Dog('Fig', 2, target.times, target.styles),
            Dog('Pip', 3, target.times, frozenset(['walk'])),
            Dog('Bud', 3, target.times, target.styles, False)]
    for suggestion in suggest(target, pool):
        print(suggestion)
