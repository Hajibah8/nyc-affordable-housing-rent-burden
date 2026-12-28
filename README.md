# NYC Affordable Housing and Rent Burden
Analyzing the geographic alignment between newly constructed affordable housing and rent burden across NYC Community Districts, 2016–2025.

## Research Question
Were newly constructed affordable units completed between 2016 and 2025 concentrated in the Community Districts with the highest rent burden, as measured by the 2020 to 2024 ACS?

## Project Overview
This project examines whether newly constructed affordable housing completed between 2016 and 2025 was geographically aligned with areas experiencing higher rent burden across NYC's 59 Community Districts.

## Research Decisions
- Study period: 2016–2025.
- Housing type: New construction only; preservation is excluded.
- Geographic unit of analysis: 59 residential Community District Tabulation Areas (CDTAs), used as approximations of NYC's 59 Community Districts.
- Rent burden: Renter households spending at least 30% of household income on gross rent.

## Data Sources
1. NYC Open Data — Affordable Housing Production by Building: https://data.cityofnewyork.us/d/hg8x-zxpr
2. U.S. Census Bureau — 2024 ACS 5-Year Estimates, Table B25070: https://data.census.gov/table/ACSDT5Y2024.B25070

## Method
Filter completed new-construction housing records to 2016–2025 and aggregate counted units by Community District. Use an appropriate geographic crosswalk to aggregate ACS census tract household counts into Community Districts, then calculate rent-burden rates. Compare total completed units and units per 1,000 renter households against district rent burden.

Units are counted by Building Completion Date. The file has one row per building, and a project can contain buildings that finished in different years. Project Completion Date would move earlier buildings' units to the year the last building finished.

The ACS data is aggregated using NYC Planning's 2020 Census tract-to-CDTA crosswalk. Because CDTAs approximate rather than exactly match official Community District boundaries, this geographic difference will be considered when comparing ACS rent-burden rates with HPD Community Board housing-production data.

## Project Status

Data cleaning, geographic matching, and preliminary analysis have been completed.

I successfully matched all 2,327 ACS Census tract identifiers to NYC Planning's geographic crosswalk and calculated rent-burden rates for the 59 residential CDTAs.

For the HPD analysis, I identified 3,429 New Construction building-level records completed between 2016 and 2025, representing 88,008 reported counted affordable housing units. One qualifying building record has a missing counted-unit value, which I documented rather than treating it as zero.

I also validated all 59 Community Board codes and completed a preliminary geographic comparison between affordable housing production and rent burden.

I compared the top 20%, 25%, and 30% highest-rent-burden districts and selected the top 30% as my primary high-need threshold.

The top 30% included 18 districts, accounting for 43.72% of reported completed affordable housing units and 32.77% of estimated rent-burdened households.

The sensitivity checks, approximate ACS district margins of error, and analysis of completed units per 1,000 renter households have been completed. December mentor follow-up checks further investigate older missing completion dates and compare selected district production rates with the district median.

## December 9 Research Findings

### High-Need Threshold Comparison

I compared the top 20%, 25%, and 30% of NYC's 59 residential Community District Tabulation Areas (CDTAs) based on estimated rent-burden rates.

I selected the top 30% (18 districts) as my primary high-need threshold. This is the most conservative of my three tested thresholds because the concentration ratio decreases from 1.71 at the top 20% to 1.33 at the top 30%, but remains above 1.

Under the top 30% threshold, the selected districts accounted for 43.72% of reported completed affordable housing units and 32.77% of estimated rent-burdened households.

I also found that 41 of the 59 districts (69.5%) had estimated rent-burden rates above 50%, suggesting that rent burden is widespread across NYC.

### District-Level Findings

I created a ranked table of all 59 districts showing rent-burden rates, completed affordable housing units, and completed units per 1,000 renter households.

Three districts added when expanding from the top 20% to the top 25% were particularly interesting:

- BX11: 275 completed units; 9.15 units per 1,000 renter households.
- BK12: 119 completed units; 3.14 units per 1,000 renter households.
- QN04: 186 completed units; 4.66 units per 1,000 renter households.

Together, these districts accounted for only 580 completed units despite having relatively high estimated rent-burden rates.

This suggests that housing production was not distributed evenly across all high-rent-burden districts.

### ACS Margins of Error

I calculated approximate 90% margins of error using ACS Census tract estimates and aggregated them to the district level.

I examined districts ranked 10th through 22nd, focusing on the boundaries of my three thresholds.

The confidence intervals for districts immediately above and below each threshold overlapped substantially.

For example, QN10 (rank 18) had an estimated rent-burden rate of 56.42%, compared with 56.22% for SI01 (rank 19).

These findings suggest uncertainty in the exact rankings near my thresholds. I will account for this uncertainty when interpreting my results rather than assuming that districts close to the cutoff have meaningfully different rent-burden rates.

### New Construction Missing-Date Investigation

I repeated my missing-date analysis using New Construction records only, rather than the full HPD dataset.

Of the 4,766 New Construction building-level records, 758 (15.90%) were missing Building Completion Dates.

Among the 2,949 New Construction records with Project Start Dates between 2014 and 2022, 129 (4.37%) had missing completion dates.

For this older group, Queens had the highest missing-date percentage at 7.13%, while Staten Island had the lowest at 0.51%.

Missing dates were also more common among recently started New Construction projects. However, a missing completion date does not by itself confirm whether a building is unfinished or whether its documentation is incomplete.

### Geographic Matching

I used NYC Planning's Census tract-to-CDTA crosswalk to aggregate ACS estimates into 59 residential CDTAs.

The HPD dataset identifies geographic areas using Community Board codes, such as `BK-05`, while the ACS analysis uses CDTA codes such as `BK05`.

I standardized the HPD codes by removing the hyphens and joined the two datasets using their corresponding district identifiers.

All 59 geographic codes matched successfully.

Because CDTAs approximate official Community District boundaries, the results remain subject to geographic boundary differences.

### Research Visualizations

**Chart 1 — Rent Burden vs. Affordable Housing Production**

![Rent burden versus completed units per 1,000 renter households](chart1_rent_burden_vs_units.png)

**Chart 2 — High-Need Threshold Comparison**

![Top 20%, 25%, and 30% threshold comparison](chart2_threshold_comparison.png)

### Research Data Outputs

- [Ranked 59-District Table](ranked_59_districts.csv)
- [ACS District Margins of Error](acs_cdta_rent_burden_moe.csv)

These results describe geographic patterns in reported affordable housing production. They do not establish that production was sufficient to meet housing need, that rent-burdened households received these units, or that new construction reduced rent burden.

## December 2026 Mentor Follow-Up

### Older New Construction records with missing completion dates

Among **2,949** New Construction building records with Project Start Dates in **2014–2022**, **129 (4.37%)** lack a reported Building Completion Date. Matching Community Board codes to the primary top-30% (18-district) rent-burden classification produced:

| Group | Older New Construction records | Missing completion dates | Missing rate |
|---|---:|---:|---:|
| Top 18 highest-rent-burden districts | 1,001 | 47 | 4.70% |
| Remaining 41 districts | 1,948 | 82 | 4.21% |
| **Total** | **2,949** | **129** | **4.37%** |

All 129 missing-date records matched a residential district. QN12 had the highest district count (11). The missing-date rates are relatively similar between the two groups, although slightly higher in the top 18. **A missing date does not prove a building was completed**, so these records were not added to completed-unit totals; the 1.33 concentration ratio describes *reported completed units* only.

**Reproduce and inspect:** [Python analysis](mentor_followup_analysis.py) · [Group-level rates](mentor_older_missing_by_group.csv) · [District breakdown](mentor_older_missing_by_district.csv) · [HPD notebook](02_hpd_missing_dates_analysis.ipynb).

### Citywide district median comparison

Across the 59 residential CDTAs, the **unweighted median district rate** is **20.82 reported completed units per 1,000 renter households**. This differs from the aggregate citywide rate obtained by dividing citywide total units by citywide renter households.

| District | Rank by estimated rent burden | Completed units | Units per 1,000 renter households |
|---|---:|---:|---:|
| BX11 | 13 | 275 | 9.15 |
| BK12 | 14 | 119 | 3.14 |
| QN04 | 15 | 186 | 4.66 |

All three are below the median district production rate, despite their relatively high estimated rent-burden rates. These results describe geographic patterns and do not measure whether local demand was met.

**Reproduce and inspect:** [Python analysis](mentor_followup_analysis.py) · [59-district ranked data](ranked_59_districts.csv) · [ACS notebook](NYC_rent_burden_analysis.ipynb).

### ACS rent-burden-rate margins of error

The estimated rent-burdened renter-household count is a **subset** of the renter households with a computed rent-to-income ratio. Published tract-level count MOEs were aggregated approximately as the square root of the sum of squared MOEs; the combined numerator and denominator MOEs were then used with the Census Bureau's **proportion** procedure for district rates, not the general ratio procedure by default:

`MOE(p) ≈ sqrt(MOE(A)^2 − p^2 × MOE(B)^2) / B`, where `A` is estimated rent-burdened renter households, `B` is renter households with computed rent-to-income ratio, and `p = A/B`.

The calculation includes a general-ratio fallback for negative quantities under the square root; none of the 59 districts required it. These are **approximate 90% MOEs** because covariance is not fully accounted for. Overlap between neighboring districts' intervals suggests caution around cutoff rankings, but interval overlap alone is not a formal test of significance.

**Reproduce and inspect:** [ACS notebook](NYC_rent_burden_analysis.ipynb) · [ACS MOE output](acs_cdta_rent_burden_moe.csv) · [Census ACS margins-of-error guidance](https://www.census.gov/programs-surveys/acs/technical-documentation/code-lists.html).

## Limitations
ACS 2024 five-year estimates represent 2020–2024 rather than annual rent burden for 2016–2025. Geographic boundaries require careful matching, and housing production does not necessarily indicate that units reached the most rent-burdened households.

This is a geographic alignment analysis. It cannot show whether units were intended for rent-burdened households, whether those households could afford them, or whether construction changed burden.

Production covers 2016 to 2025 while burden covers 2020 to 2024, so the data cannot show whether production responded to earlier need.

Because the ACS uses survey estimates, rent-burden rates are subject to sampling uncertainty. Approximate margins of error were calculated to examine the precision of district-level estimates; classifications close to the high-need cutoff remain uncertain.
