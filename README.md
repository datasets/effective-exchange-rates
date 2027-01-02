In real terms the Japanese yen is worth about a third of what it was at its 1995 peak. Against a trade-weighted basket of 64 partners' currencies, adjusted for differences in inflation, it stood at 67 in November 2026 (2020 = 100), close to the low of 65 it hit in July 2026 (the lowest since the broad series began in 1994), against 194 in April 1995; on the narrower basket that goes back to 1964, July was a 61-year low. China's renminbi moved the other way, gaining three-quarters since 1994. This dataset gives the Bank for International Settlements' monthly nominal and real effective exchange rates for 64 economies.

## What stands out

- **The yen's long slide**: from 194 in April 1995 to 67 in November 2026 on the real broad index, a fall of two-thirds.
- **The renminbi's long climb**: from 53 in January 1994 to a peak of 107 in March 2022; it was 94 in November 2026.
- **The dollar is near its strongest since 1994**: 109 in November 2026, after a high of 114 in January 2025 and a low of 78 in July 2011.

## Stories from this data

- [Why did Japan get so cheap?](https://datahub.io/blog/cheap-japan): In 2000 a Big Mac cost more in Japan than in America. Today it costs half as much, and less than in China, Thailand or South Korea. The weak yen is only half the reason.

## Data

- `data/eer-monthly.csv`: one row per month, economy, type and basket: the nominal and real effective exchange rate indices (2020 average = 100) on the broad basket (64 economies, from January 1994) and the narrow basket (27 economies, from January 1964; the narrow nominal index covers 26, without Mexico).

An effective exchange rate is a weighted average of a currency's exchange rates against its trading partners' currencies, with weights from trade flows; a higher index means a stronger currency. The real index adjusts for relative consumer prices, so it measures how competitive a country's goods are; the nominal index does not. Compare an economy with itself over time, not index levels across economies: each index is 100 in 2020 by construction. Countries with very high inflation (Argentina, Türkiye) have nominal indices that fall by orders of magnitude.

## Source and licence

Bank for International Settlements, [Effective exchange rates](https://data.bis.org/topics/EER) (dataflow WS_EER), from its [bulk download](https://data.bis.org/static/bulk/WS_EER_csv_flat.zip); daily nominal series in the same file are left out. The [BIS terms](https://data.bis.org/help/legal) allow unrestricted use provided the BIS is cited as the source; use must not imply BIS endorsement, and a commercial product must not charge extra for including the statistics. We label the package CC-BY-4.0 to match. Please credit the Bank for International Settlements.

## Upkeep

Updated monthly. The BIS adds each month's figures about mid-month; a GitHub Actions job checks weekly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for November 2026.
