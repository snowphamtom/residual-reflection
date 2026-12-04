"""Reflection from the measured scope.

No fetch. No movement.
Constants: the certain inventory and the n=11 center line.
Triangulation and graphing read from these.
"""

# Measured scope (historical, certain)
CENTER = 11
CENTER_L = 3.877083590023

SCOPE = {
    5:  2.7071067812,
    10: 3.797162,
    11: CENTER_L,
}

def reflect(n):
    """Observe n against the center line.
    Returns the certain residual if labeled, else the distance only."""
    if n in SCOPE:
        return {
            "n": n,
            "certain": True,
            "L": SCOPE[n],
            "distance_from_center": abs(n - CENTER),
            "center": CENTER,
            "center_L": CENTER_L,
        }
    return {
        "n": n,
        "certain": False,
        "distance_from_center": abs(n - CENTER),
        "center": CENTER,
        "center_L": CENTER_L,
    }

def triangulate(n):
    """Graph n relative to the center and the nearest certain points."""
    r = reflect(n)
    left = max((k for k in SCOPE if k <= n), default=None)
    right = min((k for k in SCOPE if k >= n), default=None)
    r["left_certain"] = left
    r["right_certain"] = right
    if left is not None:
        r["left_L"] = SCOPE[left]
    if right is not None:
        r["right_L"] = SCOPE[right]
    return r

if __name__ == "__main__":
    for n in (5, 10, 11, 12, 17):
        print(triangulate(n))
