"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import numpy as np
import pandas as pd

import worldbank as wb

CODES = {"all": "SE.PRM.CMPT.ZS", "girls": "SE.PRM.CMPT.FE.ZS", "boys": "SE.PRM.CMPT.MA.ZS", "cannot_read": "SE.LPV.PRIM"}
LAST = 2025
AHEAD = 5                  # years to look ahead in the forecast test


def latest(table, people, since):
    """Each country's last figure, if it is recent enough."""
    rows = [(code, name, table.loc[code].last_valid_index()) for code, name in people["name"].items() if code in table.index]
    rows = [(code, name, year, table.loc[code, year]) for code, name, year in rows if year is not None and year >= since]
    return pd.DataFrame(rows, columns=["code", "country", "year", "value"]).sort_values("value")


def forecast_test(table, people):
    """Miss of a ten-year trend and of 'no change', five years ahead, at every past date that allows it."""
    rows = []
    for code in people.index.intersection(table.index):
        line = table.loc[code].dropna()
        for year in range(2005, LAST - AHEAD + 1):
            window = line[(line.index > year - 10) & (line.index <= year)]
            if year in line.index and year + AHEAD in line.index and len(window) >= 5:
                slope = np.polyfit(window.index.to_numpy(float) - year, window.to_numpy(), 1)[0]
                truth = line[year + AHEAD]
                rows.append((code, year, abs(line[year] + slope * AHEAD - truth), abs(line[year] - truth)))
    return pd.DataFrame(rows, columns=["code", "year", "trend", "same"])


def main():
    """Build everything."""
    data = {key: wb.load(code) for key, code in CODES.items()}
    people = wb.countries(CODES["all"])
    done, read = latest(data["all"], people, 2020), latest(data["cannot_read"], people, 2015)
    test = forecast_test(data["all"], people)
    region = data["cannot_read"].loc["SSF"].last_valid_index()
    kenya, kenya_read = data["all"].loc["KEN"].dropna(), data["cannot_read"].loc["KEN"].dropna()
    gap = data["boys"].loc["SSF"] - data["girls"].loc["SSF"]
    head = {
        "last": LAST, "africa": round(data["all"].loc["SSF", LAST]), "africa_2000": round(data["all"].loc["SSF", 2000]), "world": round(data["all"].loc["WLD", LAST]),
        "africa_gap_2000": round(float(gap[2000]), 1), "africa_gap": round(float(gap[LAST]), 1),
        "recent": len(done), "below90": int((done["value"] < 90).sum()),
        "read_year": int(region), "africa_cannot": round(data["cannot_read"].loc["SSF", region]), "world_cannot": round(data["cannot_read"].loc["WLD", region]),
        "kenya_year": int(kenya.index[-1]), "kenya": round(kenya.iloc[-1]), "kenya_read_year": int(kenya_read.index[-1]), "kenya_cannot": round(kenya_read.iloc[-1]),
        "class_can_read": round(30 * (1 - kenya_read.iloc[-1] / 100)),
        "tests": len(test), "test_countries": int(test["code"].nunique()), "miss_trend": round(float(test["trend"].mean()), 1), "miss_same": round(float(test["same"].mean()), 1),
    }
    wb.write_table("completion_latest", done.round(1))
    wb.write_table("reading_latest", read.round(1))
    wb.write_table("forecast_test", test.round(2))
    wb.publish(4, head, {k: data[k] for k in ("all", "girls", "boys")}, people,
               lowest=done.head(10).round(1).to_numpy().tolist(), reading=read.round(1).to_numpy().tolist())
    return done, read


if __name__ == "__main__":
    main()
