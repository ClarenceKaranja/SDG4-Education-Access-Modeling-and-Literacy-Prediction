# SDG 4: Who finishes primary school, and can they read?

An interactive dashboard on who completes primary school and who can read at age ten. Part of a series with one project for each Sustainable Development Goal.

**Finding.** In Sub-Saharan Africa, about 69 of every 100 children complete primary school, up from 53 in 2000. But in 2019, an estimated 86 of every 100 ten-year-olds there could not read a short, simple text.

![Two charts. Left: girls and boys completing primary school in Sub-Saharan Africa since 2000, with the gap nearly closed. Right: the share of ten-year-olds who cannot read a short text in Kenya, Burundi, Ethiopia, South Africa and the world.](results/completion_and_reading.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how many ten-year-olds in a Kenyan class can read, then check
- compare girls and boys in any country
- see where the fewest children finish primary school
- see where children cannot yet read
- see why there is no forecast

## Problem

SDG 4 promises every child a good primary education. That means finishing school and learning there. This project looks at both.

## Key findings

- The primary completion rate in Sub-Saharan Africa was 69% in 2025, up from 53% in 2000. The world figure was 89%.
- The gap between girls and boys in Sub-Saharan Africa narrowed from 9.8 to 1.5 points.
- In Kenya, 79 of every 100 ten-year-olds could not read and understand a short text in 2023, or were not in school. Kenya's completion rate was 102% in 2016, its latest figure.
- A trend forecast missed by 8.4 points on average over five years. Assuming no change missed by 6.2. No forecast is published.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Primary completion rate, % | `SE.PRM.CMPT.ZS` | UNESCO Institute for Statistics |
| The same, girls | `SE.PRM.CMPT.FE.ZS` | UNESCO Institute for Statistics |
| The same, boys | `SE.PRM.CMPT.MA.ZS` | UNESCO Institute for Statistics |
| Learning poverty: ten-year-olds who cannot read a short text, % | `SE.LPV.PRIM` | World Bank and UNESCO Institute for Statistics |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- The completion rate counts new pupils in the last year of primary school against all children of that age. It shows who reaches the last year, not who passes it.
- Some countries have no recent figure. Kenya's latest completion rate is for 2016.
- Some low figures are sudden falls from earlier ones, as in Kuwait, São Tomé and Príncipe and the British Virgin Islands. They may come from a change in counting, so treat them with care.
- Regional figures include estimates for countries that did not report.
- Reading figures come from different tests in different years, so small differences between countries mean little.
- Reading figures also count children who are out of school as unable to read.

## Methods

1. **Recent figures.** Each country's latest completion rate, if it is for 2020 or later.
2. **Reading.** Each country's latest learning poverty figure since 2015.
3. **Forecast test.** For every country and year from 2005 with enough data, a straight line through the last ten years was carried forward five years and compared with the real figure and with no change.
4. **Change of plan.** The first version of this project planned mixed-effects models and literacy predictions. The simple trend lost to no change, and too few countries have repeated reading tests, so neither is published.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Add completion of secondary school.
- Add county-level results for Kenya if official open data allow it.

Author: Clarence Karanja
