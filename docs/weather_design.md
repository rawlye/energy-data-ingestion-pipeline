1. Goal
- the analysts need to analyze the planned energy of the plants against the weather, to make sure
the plans make sense, or to optimize the plans for specific time periods.

2. Users and how they use it:
- analysts
- each month they check the data against the plans and find trends, suggestions to optimize the plans
- they compare the plan reports month by month.
- if a month looks off, they want to dig in. the'll look into specific days
- sometimes they peek inside it during the month aswell.

3. Out of scope:
- No calculations or KPis. Data only.
- Day by day only. No hourly data.
- No past the first plan, no future. Only as long as the plans go.
- No concrete location per plant city or whatever
- No models for prediction or anything


4. Requirements:
- Missing data: Missing days stays empty. The're never filled with estimated values.
- Daily data, but need to be usable for month to month comparisons
- split according to the geographical regions of Czech Republic
- if 2-3 days are missing it's okay, but it needs to be specificed so the analysts know about it
- if half of the month should be missing, it's wrong and unusable for them.
- make missing data checkable - they need to know that day is missing
- solar = sun, hydro = rain, wind = wind. temperature if I think it's important - maybe for solar.
- freshness = before 1st week every month... but maybe refresh it like every 10 days because they peek in during the month
- location = regions of Czech Republic corresponding to the plants regions (South, West, East, North)


5. Decisions I own
- how to incorporate every day data but also month-to-month comparisons?
- how does it refresh and how often?
- how to show the weather for each region? what exact location point to state?
- the grain ? one weather attribute per technology, on one day ?
- how should I name it and what measurements so the analysts understand what they are looking at?
- how to make the missing data checkable? so they know it's missing?



6. Design decisions
- Grain: one row = one day in one region → fact_weather_daily
- Measures: sunshine, rain, max wind speed, mean temperature
- dim_region: region_key, region, city, latitude, longitude
- Plans also get a region_key (option A), so both facts share dim_region
- Date: the fact stores weather_date plus a monthly date_key that links to dim_date (option C)
- Source: Open-Meteo historical archive (free, no key). Attribution: CC BY 4.0, which goes in the README later.
