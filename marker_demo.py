"""Synthetic red-marker experiment with a distractor and known translation."""
from math import dist


def detect(points):
    accepted = [(x, y) for x, y, (r, g, b) in points
                if r > 130 and r - g > 60 and r - b > 60]
    if len(accepted) <= 450:
        return None
    return tuple(sum(axis) / len(accepted) for axis in zip(*accepted))


def scene(red, gain, shift):
    for y in range(40):
        for x in range(80):
            rgb = (red, 55, 45) if 8 <= x < 32 and 8 <= y < 32 else (150, 150, 150)
            if 50 <= x < 60:
                rgb = (30, 80, 230)
            yield x + shift, y, tuple(round(v * gain) for v in rgb)


if __name__ == "__main__":
    for gain, shift, expected in [(1, 0, 30), (1, 16, 30), (.6, 0, 13), (.5, 16, 0)]:
        passed = 0
        for red in range(184, 244, 2):
            point = detect(scene(red, gain, shift))
            if point is not None and dist(point, (19.5 + shift, 19.5)) <= 5:
                passed += 1
        print(f"gain {gain:.2f} | shift {shift:2} px | {passed}/30")
        assert passed == expected
