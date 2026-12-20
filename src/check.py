"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read


def slope(points):
    """Least-squares slope of [(x, y), ...]."""
    mx, my = (sum(p[i] for p in points) / len(points) for i in (0, 1))
    return sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)


def main():
    """Run every check."""
    head, data = opening()
    done, girls, boys, cannot = (read(c) for c in ("SE.PRM.CMPT.ZS", "SE.PRM.CMPT.FE.ZS", "SE.PRM.CMPT.MA.ZS", "SE.LPV.PRIM"))
    points_match(data, {"all": (done, 1), "girls": (girls, 1), "boys": (boys, 1)})

    def recent(raw, since):
        return {c: (max(raw[c]), raw[c][max(raw[c])]) for c in data["countries"] if raw.get(c) and max(raw[c]) >= since}

    now, reading = recent(done, 2020), recent(cannot, 2015)
    expect([r[0] for r in data["lowest"]] == sorted(now, key=lambda c: now[c][1])[:10], "the ten lowest completion rates match")
    expect({r[0] for r in data["reading"]} == set(reading) and all(reading[c][0] == y and abs(reading[c][1] - v) < 0.0501 for c, _, y, v in data["reading"]), "reading figures match the raw file")

    trend, same, places = [], [], set()
    for code in data["countries"]:
        line = done.get(code, {})
        for year in range(2005, 2021):
            window = [(y, v) for y, v in line.items() if year - 10 < y <= year]
            if year in line and year + 5 in line and len(window) >= 5:
                trend.append(abs(line[year] + 5 * slope(window) - line[year + 5]))
                same.append(abs(line[year] - line[year + 5]))
                places.add(code)
    expect(sum(same) < sum(trend), "no change beats the trend, so no forecast is published")
    last, ke, kr = 2025, max(done["KEN"]), max(cannot["KEN"])
    region = max(cannot["SSF"])
    truth = {
        "last": max(done["SSF"]), "africa": done["SSF"][last], "africa_2000": done["SSF"][2000], "world": done["WLD"][last],
        "africa_gap_2000": boys["SSF"][2000] - girls["SSF"][2000], "africa_gap": boys["SSF"][last] - girls["SSF"][last],
        "recent": len(now), "below90": sum(v < 90 for _, v in now.values()), "read_year": region, "africa_cannot": cannot["SSF"][region], "world_cannot": cannot["WLD"][region],
        "kenya_year": ke, "kenya": done["KEN"][ke], "kenya_read_year": kr, "kenya_cannot": cannot["KEN"][kr], "class_can_read": 30 - 0.3 * cannot["KEN"][kr],
        "tests": len(trend), "test_countries": len(places), "miss_trend": sum(trend) / len(trend), "miss_same": sum(same) / len(same),
    }
    headline(head, truth, dict.fromkeys(("africa", "africa_2000", "world", "africa_cannot", "world_cannot", "kenya", "kenya_cannot", "class_can_read"), 0.5001))
    claims(f"In Sub-Saharan Africa, about {head['africa']} of every 100 children complete primary school, up from {head['africa_2000']} in 2000. But in {head['read_year']}, an estimated {head['africa_cannot']} of every 100 ten-year-olds there could not read a short, simple text.")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
