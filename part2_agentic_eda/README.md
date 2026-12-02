# Part 2: Agentic EDA with the Colab Data Science Agent

**Video walkthrough:** `YOUTUBE_LINK_PART2` (placeholder, to be added)

Tool: the Data Science Agent built into Google Colab (Gemini), listed in the course slide deck
([announcement](https://developers.googleblog.com/en/data-science-agent-in-colab-with-gemini/)).
Instead of writing the EDA code by hand, we give the agent a goal; it plans, writes code and runs it.

## Notebooks written by the agent

| Notebook | Input |
|---|---|
| [airbnb_agent_eda.ipynb](airbnb_agent_eda.ipynb) | NYC Airbnb 2019 without host names and host ids |
| [power_agent_eda.ipynb](power_agent_eda.ipynb) | Household power resampled to hourly means |

All code cells have output and no errors. The final written summaries (prompt 5) were answered in the Gemini chat panel rather than in the notebooks. They are copied here: [Airbnb](airbnb_agent_summary.md), [household power](power_agent_summary.md).

## Verification: what the agent got right

| Claim or step | Check |
|---|---|
| Airbnb: missing review fields are structural | Correct: all 10,052 have zero reviews, same as the Part 1 analysis |
| Airbnb: 11 listings have price 0 | Correct |
| Power: no timestamps are absent, values are missing | Correct (432 hours; Part 1 has 431 because it drops the incomplete first and last hours) |
| Power: `Global_intensity` is almost identical to the target (r = 0.999) | Correct, and a leak if used for the same hour; the chat summary also says to exclude it |

## Verification: what needed correction

Reproduce with `python make_agent_inputs.py` and then `python verify_agent_claims.py`.

| What the agent did | Problem found |
|---|---|
| Chose linear interpolation as the lowest-error imputation method (shown in its metric table) | It hid only random single hours. In the real data 425 of 432 missing hours are in gaps of 6 hours or more, where a seasonal mean has lower error (6 h: 0.575 vs 0.635 kW; 24 h: 0.557 vs 0.739 kW) |
| Computed the seasonal imputation mean | The mean uses the whole series, including future values, although a code comment discusses avoiding that |
| Flagged anomalies with a global z-score above 3 | All 429 flagged hours are high ones; no unusually low hour can be flagged, and hour of day and season are ignored |
| Ranked 2006-12-16 as the second most anomalous day | Artifact: that day has only 7 observed hours (the recording starts in the evening) |
| Chose k = 4 clusters from the elbow plot | Silhouette score does not support it: k = 2 is 0.332, k = 4 is 0.252, the lowest of k = 2 to 7 |
| Cluster step | The profiling cells appear twice, and the notebook does not describe the clusters in words |
| Removed prices of 0 and above $1,000 (250 rows) | The $1,000 limit is a judgement call applied to price only; 14 listings with a minimum stay above 365 nights remain |

## Verification: claims in the chat summaries

| Agent claim | Check |
|---|---|
| Airbnb: 20.56% of listings have missing review fields because they have no reviews | Correct |
| Airbnb: segments include "Highly-rated traveler favorites" | Unsupported: the data has no ratings, only review counts |
| Airbnb: segments include "Corporate" | Unsupported: no column describes the guest or the purpose of the stay |
| Power: no persistent long-term trend | Broadly supported: yearly means for 2007 to 2010 are 1.06 to 1.12 kW |
| Power: weekends use more power | Correct: 1.23 kW against 1.04 kW on weekdays |
| Power: space heating and occupancy are the principal drivers | Unsupported: there is no temperature or occupancy data |
| Power: daily and weekly patterns are exceptionally clean and consistent | Overstated: in Part 1, repeating the previous day or week gives a negative R² on the test period |
| Power: linear interpolation is best for typical gaps | Misleading: 5 of the 12 hourly gaps are one hour, but 425 of the 432 missing hours are in 7 gaps of 15 hours or more |
| Power: the largest spikes occurred over winter holidays and were explained | Overstated: only 4 of the 12 flagged days are in December (one has just 7 hours), and the notebook gives no explanation |

## Agent versus manual work

- **Faster:** the agent produced standard profiling, plots and a first pass at every task from short prompts.
- **Weaker:** it did not test its method choices against the structure of the data (gap lengths, incomplete days, cluster quality).
- **Lesson:** treat its output as a draft and check each conclusion.

## Prompts used

Airbnb:

1. Perform exploratory data analysis on airbnb_for_agent.csv. Profile every column, quantify missing values and duplicates, and visualise distributions and relationships with price. Explain each finding.
2. Investigate whether the missing values are random or structural, and recommend an imputation strategy with evidence.
3. Find outliers and anomalies, compare at least two detection methods, and say which rows you would remove and why.
4. Cluster the listings without using price, choose the number of clusters with a justification, and describe each cluster.
5. Summarise the five most important findings and list any assumptions or weaknesses in your own analysis.

Household power:

1. Perform exploratory time series analysis on power_hourly_for_agent.csv. The target is Global_active_power. Check gaps, trend, daily, weekly and yearly seasonality, autocorrelation and stationarity.
2. Compare several imputation methods for the gaps by hiding observed values, and choose one. Say whether it uses future values.
3. Detect anomalous hours and days and explain them.
4. Which columns would leak information if used to forecast the next hour of Global_active_power?
5. Summarise the five most important findings and list any assumptions or weaknesses in your own analysis.
