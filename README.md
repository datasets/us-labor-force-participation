In 1948 a third of American women were working or looking for work, against 87% of men. Now it is 57% of women and 67% of men. This is the US labor force participation rate: the share of people who either have a job or are actively looking for one. The data gives it for men, women and everyone, every month from January 1948 to November 2026, for all adults and for ages 25 to 54.

## What stands out

- **The gap between men and women has shrunk from 55 points to about 10.** It has been about 10 points since 2024.
- **Women's rate peaked at 60.3% in April 2000** and has been below 60% since April 2001. It passed 50% for the first time in June 1978.
- **Women aged 25 to 54 are above their 2000 peak**: about 78% in 2026, against 77.3% in April 2000. So the fall in the rate for all women since 2000 did not come from women in their main working years.
- **Fewer men work or look for work, and not only because more are retired.** Among men aged 25 to 54 the rate fell from 97% in 1948 to 88% in 2014. It dipped again in the pandemic and was back at 89% in November 2026.

## Data

`data/participation-rate.csv` has one row per month, age group and sex.

- `month`: the first day of the month.
- `age_group`: `16 and over` (no upper limit, so retired people count in the total) or `25 to 54`.
- `sex`: `All`, `Men` or `Women`.
- `participation_rate`: percent, seasonally adjusted.
- `series_id`: the Bureau of Labor Statistics' code for the series.

People in the armed forces, prisons and nursing homes are left out. Someone with no job who is not looking for one, such as a full-time parent, is outside the labor force.

## Caveats

- **October 2025 is blank.** The government shutdown stopped the survey that month.
- **Small moves mean little.** The rates come from a sample survey. A change of 0.1 or 0.2 points from one month to the next is noise.
- **Recent years get revised.** Each January the Bureau recalculates the seasonal adjustment for the previous five years.
- **Some steps are changes in the survey.** It was redesigned in January 1994, and new population estimates come in with each January's figures. Those of January 2026 lowered the overall rate by 0.4 points, so part of the drop from December 2025 is not real. Earlier months were not revised.

## Source and licence

US Bureau of Labor Statistics, [Current Population Survey](https://www.bls.gov/cps/), from its [bulk data files](https://download.bls.gov/pub/time.series/ln/), retrieved 22 December 2026. The data is in the public domain as a work of the US government ([17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105)). The Bureau says what it publishes "is in the public domain" and [asks to be cited as the source](https://www.bls.gov/opub/copyright-information.htm). BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.

## Upkeep

Updated monthly. A GitHub Actions job runs `python3 scripts/build.py` on the 11th and 21st and commits the file if the data checks pass. The figures quoted above are from the data published on 4 December 2026.
