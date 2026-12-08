"""Totals from Victoris Ledger trip JSONs, for resume bullets.

Usage: python victoris_stats.py <trips-dir>      (trips/<VEHICLE>/*.json)
       python victoris_stats.py --selftest
"""
import json, sys
from pathlib import Path


def stats(trips):
    km = sum(t.get("petrolKm", 0) + t.get("cngKm", 0) for t in trips)
    days = sorted({t["startMs"] for t in trips})
    return {
        "trips": len(trips),
        "vehicles": sorted({t.get("vehicle", "?") for t in trips}),
        "km": round(km),
        "cng_share_pct": round(100 * sum(t.get("cngKm", 0) for t in trips) / km, 1) if km else 0,
        "cost_rs": round(sum(t.get("costRs", 0) for t in trips)),
        "avg_econ_score": round(sum(t.get("econScore", 0) for t in trips) / len(trips), 1) if trips else 0,
        "first_ms": days[0] if days else None,
        "last_ms": days[-1] if days else None,
    }


def selftest():
    s = stats([
        {"startMs": 1, "petrolKm": 1, "cngKm": 3, "costRs": 10, "econScore": 80, "vehicle": "A"},
        {"startMs": 2, "petrolKm": 0, "cngKm": 4, "costRs": 5, "econScore": 60, "vehicle": "B"},
    ])
    assert s["trips"] == 2 and s["km"] == 8 and s["cng_share_pct"] == 87.5
    assert s["cost_rs"] == 15 and s["avg_econ_score"] == 70 and s["vehicles"] == ["A", "B"]
    assert stats([])["km"] == 0
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        files = sorted(Path(sys.argv[1]).glob("*/*.json"))
        print(json.dumps(stats([json.loads(f.read_text()) for f in files]), indent=2))
