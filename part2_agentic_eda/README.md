# Part 2: Agentic EDA with the Colab Data Science Agent

Tool: the Data Science Agent built into Google Colab (Gemini), listed in the course slide deck
([announcement](https://developers.googleblog.com/en/data-science-agent-in-colab-with-gemini/)).
Instead of writing the EDA code by hand, we give the agent a goal; it plans, writes code, runs it and reports.

**Video walkthrough:** `YOUTUBE_LINK_PART2` (placeholder, to be added)

**Status: not run yet.** Follow the steps below, then fill in the results table.

## Files to upload

| File | What it is |
|---|---|
| `data/airbnb_for_agent.csv` | NYC Airbnb 2019 without host names and host ids |
| `data/power_hourly_for_agent.csv` | Household power resampled to hourly means, gaps left empty |

Both are created locally by `python part2_agentic_eda/make_agent_inputs.py` and are not committed.

## Steps (repeat once per dataset, one notebook each)

1. Open <https://colab.research.google.com> and create a new notebook.
2. Open the Gemini panel (spark icon) and attach or upload the CSV.
3. Send the prompts below one at a time. Read the proposed plan before you run it.
4. When it finishes, use **Runtime > Restart and run all** to confirm the code reproduces.
5. **File > Download .ipynb** and save it here as `airbnb_agent_eda.ipynb` or `power_agent_eda.ipynb`.

## Prompts: Airbnb

1. > Perform exploratory data analysis on airbnb_for_agent.csv. Profile every column, quantify missing values and duplicates, and visualise distributions and relationships with price. Explain each finding.
2. > Investigate whether the missing values are random or structural, and recommend an imputation strategy with evidence.
3. > Find outliers and anomalies, compare at least two detection methods, and say which rows you would remove and why.
4. > Cluster the listings without using price, choose the number of clusters with a justification, and describe each cluster.
5. > Summarise the five most important findings and list any assumptions or weaknesses in your own analysis.

## Prompts: household power

1. > Perform exploratory time series analysis on power_hourly_for_agent.csv. The target is Global_active_power. Check gaps, trend, daily, weekly and yearly seasonality, autocorrelation and stationarity.
2. > Compare several imputation methods for the gaps by hiding observed values, and choose one. Say whether it uses future values.
3. > Detect anomalous hours and days and explain them.
4. > Which columns would leak information if used to forecast the next hour of Global_active_power?
5. > Summarise the five most important findings and list any assumptions or weaknesses in your own analysis.

## Results: agent versus manual analysis (fill in after running)

Check each claim against the Part 1 notebooks. Do not accept an agent claim you have not verified.

| Question | Manual result (Part 1) | What the agent said | Agree? |
|---|---|---|---|
| Airbnb: why are `reviews_per_month` values missing? | Structural: all 10,052 have zero reviews | | |
| Airbnb: invalid prices | 11 listings with price 0 | | |
| Airbnb: price distribution | Skew 19.1 raw, 0.55 after log | | |
| Power: missing data | See notebook section 2 | | |
| Power: leaking columns | Same-hour intensity, sub-metering, voltage | | |
| Anything the agent found that the manual work missed | | | |
| Anything the agent got wrong | | | |
