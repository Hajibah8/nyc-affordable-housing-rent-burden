# NYC Affordable Housing and Rent Burden
Analyzing the geographic alignment between newly constructed affordable housing and rent burden across NYC Community Districts, 2016–2025.

## Research Question
Were newly constructed affordable units completed between 2016 and 2025 concentrated in the Community Districts with the highest rent burden, as measured by the 2020 to 2024 ACS?

## Project Overview
This project examines whether newly constructed affordable housing completed between 2016 and 2025 was geographically aligned with areas experiencing higher rent burden across NYC's 59 Community Districts.

## Research Decisions
- Study period: 2016–2025.
- Housing type: New construction only; preservation is excluded.
- Geographic unit of analysis: NYC's 59 Community Districts.
- Rent burden: Renter households spending at least 30% of household income on gross rent.

## Data Sources
1. NYC Open Data — Affordable Housing Production by Building: https://data.cityofnewyork.us/d/hg8x-zxpr
2. U.S. Census Bureau — 2024 ACS 5-Year Estimates, Table B25070: https://data.census.gov/table/ACSDT5Y2024.B25070

## Planned Method
Filter completed new-construction housing records to 2016–2025 and aggregate counted units by Community District. Use an appropriate geographic crosswalk to aggregate ACS census tract household counts into Community Districts, then calculate rent-burden rates. Compare total completed units and units per 1,000 renter households against district rent burden.

Units are counted by Building Completion Date. The file has one row per building, and a project can contain buildings that finished in different years. Project Completion Date would move earlier buildings' units to the year the last building finished.

The ACS data is aggregated using NYC Planning's 2020 Census tract-to-CDTA crosswalk. Because CDTAs approximate rather than exactly match official Community District boundaries, this geographic difference will be considered when comparing ACS rent-burden rates with HPD Community Board housing-production data.

## Project Status
ACS data cleaning and Census tract-level rent-burden calculations have been completed. All 2,327 Census tract identifiers were successfully matched with the NYC Planning geographic crosswalk. Preliminary rent-burden rates have been calculated for the 59 residential Community District Tabulation Areas (CDTAs). Next steps include validating the district-level results, completing the high-need threshold comparison, and conducting HPD housing-production diagnostics before combining the datasets for the geographic alignment analysis.

## Limitations
ACS 2024 five-year estimates represent 2020–2024 rather than annual rent burden for 2016–2025. Geographic boundaries require careful matching, and housing production does not necessarily indicate that units reached the most rent-burdened households.

This is a geographic alignment analysis. It cannot show whether units were intended for rent-burdened households, whether those households could afford them, or whether construction changed burden.

Production covers 2016 to 2025 while burden covers 2020 to 2024, so the data cannot show whether production responded to earlier need.

Because the ACS uses survey estimates, rent-burden rates are subject to sampling uncertainty. Margins of error will be used to evaluate the precision of district-level estimates, particularly for districts with similar rent-burden rates near the high-need threshold. This will help assess how reliable the district classifications are.
