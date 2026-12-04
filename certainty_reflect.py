"""
Certainty identification and reflection.

A residual is certain when it is labeled and matches its record.
Certain residuals can be reflected.
Unlabeled or mismatched residuals are not reflected.
Software-only. For SBIR Topic 08 exhibit.
"""

# Labeled certainties (historical, fixed)
CERTAIN = {
    5:  2.7071067812,
    10: 3.797162,
    11: 3.877083590023,
}

def identify(n, observed_L=None):
    """Identify whether n is certain.
    If observed_L is given, it must match the label."""
    if n not in CERTAIN:
        return {"n": n, "certain": False, "reason": "unlabeled"}
    L = CERTAIN[n]
    if observed_L is not None and abs(observed_L - L) > 1e-9:
        return {"n": n, "certain": False, "reason": "mismatch", "label_L": L}
    return {"n": n, "certain": True, "L": L}

def reflect(n):
    """Reflect a certain residual. Returns None if not certain."""
    r = identify(n)
    if not r["certain"]:
        return None
    return {"n": n, "L": r["L"], "reflected": True}

if __name__ == "__main__":
    print("Certainty identification\n")
    for n in (5, 10, 11, 12, 17):
        r = identify(n)
        status = "CERTAIN" if r["certain"] else "not certain"
        extra = f" L={r['L']}" if r["certain"] else f" ({r['reason']})"
        print(f"n={n:2d}  {status}{extra}")
    print("\nReflection (certain only):")
    for n in (5, 10, 11, 12):
        ref = reflect(n)
        if ref:
            print(f"  reflected n={ref['n']} L={ref['L']}")
        else:
            print(f"  n={n} not reflected")
