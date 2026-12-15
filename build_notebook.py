import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []


def markdown(text):
    cells.append(
        nbf.v4.new_markdown_cell(text.strip())
    )


def code(text):
    cells.append(
        nbf.v4.new_code_cell(text.strip())
    )


code("""
%matplotlib inline

from src.dashboard import (
    hero,
    static_performance,
    static_tradeoff,
    static_rotation,
    performance_dashboard,
    risk_dashboard,
    tradeoff_dashboard,
    rotation_dashboard,
    correlation_dashboard
)

hero()
""")


markdown("""
<a id="overview"></a>

## Evaluating financial performance

One of the limitations of evaluating investments solely
on the basis of returns is that it neglects the risk
associated with achieving those returns. Two investments
may generate similar returns over a given period while
exhibiting drastically different levels of volatility
and historical losses.

The primary goal of MarketLens is to examine the
relationship between risk and return across the U.S.
equity market. Rather than evaluating companies and
sectors independently on the basis of their performance,
this project analyzes their returns in tandem with
their respective risk profiles.

Another major component of this project is the temporal
nature of financial performance. A sector that performs
particularly well over a six-year period may underperform
significantly in an individual year. The interactive
components of the dashboard allow users to investigate
these relationships across different time periods,
companies, and sectors.

### Research questions

1. Which companies and sectors generated the highest
   and lowest historical returns?

2. To what extent did volatility and maximum drawdown
   differ across companies and sectors?

3. Was greater historical risk associated with greater
   returns, and which investments performed best
   relative to their risk?

4. How did sector performance vary over time, and to
   what extent were sector returns correlated with
   one another?

### Dataset

The dataset used for this project was obtained from
[Kaggle](https://www.kaggle.com/datasets/darkmatternet/s-and-p-500-stocks-25-years-of-data-updated-daily)
and contains approximately 2.96 million daily stock
observations.

For the purposes of this analysis, I narrowed the
temporal scope of the dataset to 2020–2025 and retained
481 companies with complete price histories across
11 market sectors.

The primary variables used in the analysis are trading
date, closing price, stock symbol, company name, and
sector. Daily returns were calculated using consecutive
closing prices and subsequently used to derive the
measures of performance and risk presented throughout
the dashboard.

---

<a id="findings"></a>

## Key findings
""")


code("static_performance()")


markdown("""
### 1. Differences in sector performance

Information Technology was the highest-performing
sector over the selected period, generating a cumulative
return of **273.2%**. This is particularly significant
when compared to Real Estate, which generated a
cumulative return of just 44.0% over the same period.

What is interesting about this disparity, however,
is that cumulative returns alone do not provide insight
into the risk associated with achieving them. This
limitation becomes particularly apparent when comparing
Technology and Energy in the following visualization.
""")


code("static_tradeoff()")


markdown("""
### 2. The relationship between risk and return

The relationship between risk and return is best
exemplified by the comparison between Technology and
Energy. Despite exhibiting the highest annualized
volatility of all 11 sectors (39.0%), Energy generated
an annualized return of 17.5%. Technology, in contrast,
generated a return of 24.6% with a considerably lower
volatility of 28.5%.

| Historical measure | Technology | Energy |
|---|---:|---:|
| Annualized return | **24.6%** | 17.5% |
| Annualized volatility | **28.5%** | 39.0% |
| Maximum drawdown | **−34.6%** | −68.0% |
| Sharpe ratio | **0.92** | 0.61 |

This relationship is also observable in their respective
Sharpe ratios, with Technology achieving a ratio of
0.92 compared to Energy's 0.61 under the assumption
of a zero risk-free rate.

The significance of this finding lies not just in
Technology's higher returns, but in the fact that
these returns were achieved with comparatively
less volatility.
""")


code("static_rotation()")


markdown("""
### 3. The importance of time

While Technology outperformed Energy over the entirety
of the analysis period, this relationship was not
consistent on an annual basis.

In 2022, Technology experienced a loss of 25.7%,
while Energy generated a return of 63.5%. The difference
in performance between the two sectors amounted to
approximately **89.2 percentage points**. This relationship
was subsequently reversed in 2023, when Technology
generated a return of 51.7% compared to Energy's 3.5%.

This introduces another major consideration when
evaluating financial performance: the time period
over which performance is measured. Changing the
temporal scope of the analysis can substantially alter
the conclusions drawn about a particular investment.

---

## Interactive analysis

The visualizations above examine a fixed period of
six years. The following interactive components allow
users to extend this analysis by adjusting the time
period, selecting individual companies and sectors,
and comparing different measures of risk and performance.

### Using the dashboard

- Use the comparison controls to switch between
  individual stocks and market sectors.

- Adjust the year range to investigate different
  periods of market performance.

- Hold Ctrl (Windows) or Command (Mac) while clicking
  to select multiple companies or sectors.

- When comparing individual stocks, use the sector
  filter to restrict the analysis to a particular
  industry group.

Each visualization updates when its controls are changed.
""")


code("performance_dashboard()")

code("risk_dashboard()")

code("tradeoff_dashboard()")

code("rotation_dashboard()")

code("correlation_dashboard()")


markdown("""
---

## Conclusions

Across the 481 companies analyzed, the correlation
between annualized volatility and annualized return
was approximately **0.261**. While this is indicative
of a positive relationship between risk and return,
the relatively weak correlation suggests that volatility
alone is not sufficient to explain differences in
historical performance.

This is further exemplified by the comparison between
Technology and Energy as well as the variation in
sector performance across individual years.

The primary conclusion of this analysis is that
financial performance should not be evaluated
independently of risk or time. Rather, these measures
should be analyzed in tandem to establish a more
comprehensive understanding of historical investment
performance.

<a id="methodology"></a>

## Methodology and limitations

### Financial measurements

| Metric | Definition |
|---|---|
| Cumulative return | Total compounded change in investment value over the selected period. |
| Annualized return | Geometric return scaled to a year of 252 trading days. |
| Annualized volatility | Standard deviation of daily returns multiplied by the square root of 252. |
| Maximum drawdown | Largest decline in investment value relative to a previous peak. |
| Sharpe ratio | Annualized arithmetic excess return divided by annualized volatility. |
| Pearson correlation | Measure of the linear association between two variables, ranging from −1 to +1. |

### Methodological assumptions

Sector returns were calculated by taking the
equal-weighted average of constituent daily returns
and compounding them over time. This represents
hypothetical daily rebalancing without transaction costs.

For the purposes of annualization, I assumed 252
trading days per year. A risk-free rate of 0% was
used in calculating Sharpe ratios to maintain a
consistent basis of comparison across investments.

The first available closing price serves as the
starting baseline for the analysis. As a result,
the 2020 return begins after January 2, 2020.

### Limitations

A major limitation of this analysis is the use of
current constituent metadata rather than historical
S&P 500 membership. The requirement that companies
have complete price histories throughout the selected
period also introduces selection and survivorship biases.

As a result, the sector portfolios presented in this
dashboard should not be interpreted as a reconstruction
of the historical S&P 500 index.

Another limitation is that the closing prices were
used as supplied by the original dataset. Their
adjustment for dividends and corporate actions has
not been independently verified.

Finally, the relationships established throughout
this project are descriptive rather than causal.
The presence of a correlation between financial
variables does not establish that one causes the
other, nor does historical performance necessarily
reflect future performance.

### Data source

[S&P 500 Stocks — 25 Years of Data](https://www.kaggle.com/datasets/darkmatternet/s-and-p-500-stocks-25-years-of-data-updated-daily),
Kaggle.

Analysis period: January 2020–December 2025.

---

**MarketLens**

Financial Market Risk and Performance Explorer
""")


nb["cells"] = cells

nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {
        "name": "python",
        "version": "3.12"
    }
}

nbf.validate(nb)
nbf.write(nb, "MarketLens.ipynb")

print("Revised MarketLens notebook generated.")
print("Notebook cells:", len(cells))
