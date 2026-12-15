import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import ipywidgets as widgets

from IPython.display import display, HTML, clear_output
from src.analysis import summarize_returns, annual_returns

companies = pd.read_parquet("data/processed/companies.parquet")
stock_returns = pd.read_parquet("data/processed/stock_returns.parquet")
sector_returns = pd.read_parquet("data/processed/sector_returns.parquet")

metadata = companies.set_index("symbol")
stock_metrics = summarize_returns(stock_returns).join(
    metadata[["company", "sector"]]
)
sector_metrics = summarize_returns(sector_returns)

sectors = sorted(sector_returns.columns)
years = sorted(sector_returns.index.year.unique())

NAVY = "#142D46"
BLUE = "#3978A8"
TEAL = "#168B85"
ORANGE = "#D97736"
GRAY = "#8795A5"

palette = dict(zip(
    sectors,
    sns.color_palette("tab20", len(sectors))
))

palette["Information Technology"] = TEAL
palette["Energy"] = ORANGE

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#CBD5E1",
    "axes.labelcolor": NAVY,
    "axes.titlecolor": NAVY,
    "text.color": NAVY,
    "font.size": 10,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "grid.color": "#E2E8F0",
    "grid.alpha": 0.7,
    "figure.dpi": 120
})

def finish(fig):
    fig.tight_layout()
    plt.show()
    plt.close(fig)


def heading(title, description):
    anchors = {
        "01": "performance",
        "02": "risk",
        "03": "tradeoff",
        "04": "rotation",
        "05": "correlation"
    }

    number = title[:2]
    anchor = anchors.get(number, "")

    display(HTML(f"""
    <div id="{anchor}" style="
        border-left:5px solid {TEAL};
        background:#EDF4F7;
        padding:20px 24px;
        margin:38px 0 18px;
        border-radius:0 10px 10px 0;
    ">
        <div style="
            font-size:11px;
            letter-spacing:2px;
            color:{TEAL};
            font-weight:bold;
        ">
            INTERACTIVE ANALYSIS / {number}
        </div>

        <h2 style="color:{NAVY};margin:8px 0">
            {title}
        </h2>

        <p style="color:#526579;margin:0">
            {description}
        </p>
    </div>
    """))



def hero():
    display(HTML("""
    <style>
        body {
            background: #F4F7FA;
        }

        .jp-Notebook {
            max-width: 1320px;
            margin: 0 auto;
            padding: 24px;
        }

        .jp-RenderedHTMLCommon {
            line-height: 1.75;
        }

        .jp-RenderedHTMLCommon p {
            max-width: 1050px;
            font-size: 15px;
        }

        .jp-RenderedHTMLCommon h2 {
            color: #142D46;
            margin-top: 32px;
        }

        .jp-RenderedHTMLCommon h3 {
            color: #3978A8;
            margin-top: 24px;
        }

        .jp-RenderedHTMLCommon table {
            font-size: 14px;
            margin: 20px 0;
        }

        .jp-RenderedHTMLCommon th {
            background: #142D46;
            color: white;
            padding: 12px;
        }

        .jp-RenderedHTMLCommon td {
            padding: 10px 16px;
        }

        .ml-nav {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin: 20px 0 30px;
        }

        .ml-nav a {
            background: white;
            border: 1px solid #DCE5ED;
            border-radius: 7px;
            padding: 10px 15px;
            color: #142D46;
            text-decoration: none;
            font-size: 13px;
        }

        .ml-nav a:hover {
            background: #E3F3F1;
        }
    </style>

    <div style="
        background:linear-gradient(120deg,#142D46,#214B68);
        color:white;
        padding:42px;
        border-radius:14px;
        font-family:Arial,sans-serif;
    ">
        <div style="
            color:#9ECBE4;
            letter-spacing:3px;
            font-size:12px;
        ">
            FINANCIAL MARKET ANALYSIS / 2020–2025
        </div>

        <div style="
            font-size:48px;
            font-weight:700;
            margin-top:16px;
        ">
            MarketLens<span style="color:#62D2C5">.</span>
        </div>

        <div style="
            font-size:24px;
            color:#D7E8F5;
            margin-top:10px;
        ">
            Financial Market Risk and Performance Explorer
        </div>

        <p style="
            font-size:17px;
            color:white;
            margin-top:24px;
        ">
            To what extent is greater financial risk
            associated with greater returns?
        </p>

        <div style="
            border-top:1px solid #456078;
            margin-top:28px;
            padding-top:24px;
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(140px,1fr));
            gap:20px;
        ">
            <div>
                <div style="font-size:32px;font-weight:bold">
                    481
                </div>
                <div style="color:#D7E8F5">
                    Stock histories
                </div>
            </div>

            <div>
                <div style="font-size:32px;font-weight:bold">
                    11
                </div>
                <div style="color:#D7E8F5">
                    Market sectors
                </div>
            </div>

            <div>
                <div style="font-size:32px;font-weight:bold">
                    6
                </div>
                <div style="color:#D7E8F5">
                    Years of analysis
                </div>
            </div>

            <div>
                <div style="font-size:32px;font-weight:bold">
                    1,507
                </div>
                <div style="color:#D7E8F5">
                    Daily return dates
                </div>
            </div>
        </div>
    </div>

    <div class="ml-nav">
        <a href="#overview">Overview</a>
        <a href="#findings">Key findings</a>
        <a href="#performance">Performance</a>
        <a href="#risk">Risk analysis</a>
        <a href="#tradeoff">Risk and return</a>
        <a href="#rotation">Annual returns</a>
        <a href="#correlation">Correlations</a>
        <a href="#methodology">Methodology</a>
    </div>
    """))



def period_widget():
    return widgets.SelectionRangeSlider(
        options=years,
        index=(0, len(years)-1),
        description="Years:",
        continuous_update=False,
        layout=widgets.Layout(width="95%")
    )


def filter_period(data, period):
    start, end = period
    return data.loc[
        (data.index.year >= start) &
        (data.index.year <= end)
    ]


def controls_ui(controls, callback):
    import io
    import html
    from contextlib import redirect_stdout

    image = widgets.Image(
        format="png",
        layout=widgets.Layout(width="100%")
    )

    message = widgets.HTML()
    busy = False

    def update(change=None):
        nonlocal busy

        if busy:
            return

        busy = True
        original_finish = globals()["finish"]
        original_display = globals()["display"]
        messages = []
        stdout = io.StringIO()

        def render_figure(fig):
            fig.tight_layout()
            buffer = io.BytesIO()
            fig.savefig(
                buffer,
                format="png",
                dpi=110,
                bbox_inches="tight"
            )
            image.value = buffer.getvalue()
            plt.close(fig)

        def render_message(*objects, **kwargs):
            for obj in objects:
                if hasattr(obj, "data"):
                    messages.append(str(obj.data))
                else:
                    messages.append(html.escape(str(obj)))

        try:
            globals()["finish"] = render_figure
            globals()["display"] = render_message

            image.value = b""

            with redirect_stdout(stdout):
                callback()

            if stdout.getvalue().strip():
                messages.append(
                    html.escape(stdout.getvalue()).replace(
                        chr(10), "<br>"
                    )
                )

            message.value = "<br>".join(messages)

        except Exception as e:
            message.value = (
                "<b>Error:</b> " + html.escape(str(e))
            )
            raise

        finally:
            globals()["finish"] = original_finish
            globals()["display"] = original_display
            busy = False

    for control in controls:
        control.observe(update, names="value")

    update()

    display(widgets.VBox(
        list(controls) + [image, message]
    ))




def static_performance():
    data = sector_metrics.sort_values(
        "cumulative_return"
    )

    fig, ax = plt.subplots(figsize=(10, 5.8))

    colors = [
        TEAL if name == "Information Technology"
        else GRAY for name in data.index
    ]

    bars = ax.barh(
        data.index,
        data["cumulative_return"] * 100,
        color=colors
    )

    ax.bar_label(
        bars, fmt="%.1f%%", padding=5
    )
    ax.set_xlim(
        0, data["cumulative_return"].max() * 120
    )
    ax.set_title(
        "Technology led cumulative sector performance",
        loc="left"
    )
    ax.set_xlabel("Cumulative return (%)")
    ax.grid(axis="x")
    ax.set_axisbelow(True)
    finish(fig)


def static_tradeoff():
    fig, ax = plt.subplots(figsize=(10, 6))

    for name, row in sector_metrics.iterrows():
        color = (
            TEAL if name == "Information Technology"
            else ORANGE if name == "Energy"
            else GRAY
        )

        ax.scatter(
            row["volatility"] * 100,
            row["annualized_return"] * 100,
            s=100,
            color=color,
            edgecolor="white",
            linewidth=1
        )

        if name in [
            "Information Technology", "Energy",
            "Industrials", "Consumer Staples",
            "Real Estate"
        ]:
            label = name.replace(
                "Information Technology", "Technology"
            )

            ax.annotate(
                label,
                (row["volatility"] * 100,
                 row["annualized_return"] * 100),
                xytext=(-8, 9) if name == "Energy"
                else (7, 9),
                textcoords="offset points",
                ha="right" if name == "Energy" else "left"
            )

    ax.set_xlim(13, 43)
    ax.set_ylim(0, 29)
    ax.set_xlabel("Annualized volatility (%)")
    ax.set_ylabel("Annualized return (%)")
    ax.set_title(
        "The most volatile sector was not the best performer",
        loc="left"
    )
    ax.grid()
    ax.set_axisbelow(True)
    finish(fig)


def static_rotation():
    data = annual_returns(sector_returns)[[
        "Information Technology", "Energy"
    ]] * 100

    fig, ax = plt.subplots(figsize=(10, 5))

    data.rename(columns={
        "Information Technology": "Technology"
    }).plot.bar(
        ax=ax, color=[TEAL, ORANGE],
        width=0.75, rot=0
    )

    ax.axhline(0, color=NAVY, linewidth=0.8)
    ax.set_title(
        "Energy outperformed Technology by 89 percentage points in 2022",
        loc="left"
    )
    ax.set_xlabel("Year")
    ax.set_ylabel("Annual return (%)")
    ax.legend(frameon=False)
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    finish(fig)


# INTERACTIVE 1: HISTORICAL PERFORMANCE

def performance_dashboard():
    heading(
        "01 / Historical investment performance",
        "Compare how an investment in selected stocks or "
        "equal-weighted sectors would have grown over time."
    )

    level = widgets.ToggleButtons(
        options=["Sectors", "Stocks"],
        description="Compare:"
    )

    selection = widgets.SelectMultiple(
        options=sectors,
        value=("Information Technology", "Energy"),
        description="Select:",
        rows=7,
        layout=widgets.Layout(width="95%")
    )

    period = period_widget()

    def change_level(change):
        if level.value == "Sectors":
            selection.options = sectors
            selection.value = (
                "Information Technology", "Energy"
            )
        else:
            selection.options = [
                (f"{symbol} — {metadata.loc[symbol, 'company']}",
                 symbol)
                for symbol in stock_returns.columns
            ]
            selection.value = tuple(
                s for s in ["NVDA", "AAPL", "MSFT"]
                if s in stock_returns.columns
            )

    level.observe(change_level, names="value")

    def draw():
        chosen = list(selection.value)

        if not chosen:
            print("Select at least one item.")
            return

        if len(chosen) > 12:
            print("Select no more than 12 items for readability.")
            return

        data = (
            sector_returns if level.value == "Sectors"
            else stock_returns
        )

        data = filter_period(data, period.value)

        if not set(chosen).issubset(data.columns):
            return

        growth = (1 + data[chosen]).cumprod() * 100

        fig, ax = plt.subplots(figsize=(11, 5.5))

        for name in chosen:
            ax.plot(
                growth.index,
                growth[name],
                label=name,
                linewidth=1.8,
                color=palette.get(name)
            )

        ax.axhline(
            100, color=GRAY, linestyle="--", linewidth=1
        )
        ax.set_title("Growth of a hypothetical $100")
        ax.set_ylabel("Investment value ($)")
        ax.set_xlabel("Date")
        ax.legend(
            frameon=False, fontsize=9, ncol=2
        )
        ax.grid()
        finish(fig)

        final = growth.iloc[-1].sort_values(
            ascending=False
        )

        display(HTML(
            "<b>Highest ending value:</b> "
            f"{final.index[0]} — ${final.iloc[0]:,.2f}"
        ))

    controls_ui(
        [level, selection, period], draw
    )


# INTERACTIVE 2: RISK

def risk_dashboard():
    heading(
        "02 / Comparative risk analysis",
        "Compare the variability of historical returns "
        "as well as the magnitude of historical losses."
    )

    level = widgets.ToggleButtons(
        options=["Sectors", "Stocks"],
        value="Sectors",
        description="Compare:"
    )

    metric = widgets.Dropdown(
        options=[
            ("Annualized volatility", "volatility"),
            ("Maximum drawdown", "max_drawdown")
        ],
        value="volatility",
        description="Risk:"
    )

    sector = widgets.Dropdown(
        options=["All sectors"] + list(sectors),
        value="All sectors",
        description="Sector:",
        disabled=True
    )

    count = widgets.IntSlider(
        value=11,
        min=1,
        max=11,
        step=1,
        description="Show:",
        continuous_update=False
    )

    period = period_widget()

    def sync_controls(change=None):
        is_stock = level.value == "Stocks"

        sector.disabled = not is_stock

        if is_stock:
            count.max = 30
            count.value = 15
        else:
            sector.value = "All sectors"
            count.max = 11
            count.value = 11

    level.observe(sync_controls, names="value")

    def draw():
        if level.value == "Sectors":
            data = sector_returns
        else:
            data = stock_returns

            if sector.value != "All sectors":
                selected = companies.loc[
                    companies["sector"] == sector.value,
                    "symbol"
                ]

                data = data.loc[
                    :,
                    data.columns.isin(selected)
                ]

        data = filter_period(data, period.value)

        if data.empty or len(data.columns) == 0:
            print("No investments match the selected filters.")
            return

        results = summarize_returns(data)

        all_values = (
            results[metric.value].abs() * 100
        ).dropna()

        if all_values.empty:
            print("No valid risk measurements are available.")
            return

        values = (
            all_values
            .nlargest(count.value)
            .sort_values()
        )

        fig, ax = plt.subplots(
            figsize=(10, max(2.8, len(values) * 0.35 + 1.5))
        )

        colors = [
            ORANGE if name == all_values.idxmax()
            else GRAY
            for name in values.index
        ]

        ax.barh(
            values.index,
            values.values,
            color=colors,
            height=0.58
        )

        for i, value in enumerate(values):
            ax.text(
                value + max(values.max() * 0.012, 0.15),
                i,
                f"{value:.1f}%",
                va="center",
                color=NAVY
            )

        title = (
            "Annualized volatility ranking"
            if metric.value == "volatility"
            else "Maximum drawdown ranking"
        )

        ax.set_title(title, color=NAVY, fontweight="bold")
        ax.set_xlabel("Risk magnitude (%)")
        ax.set_xlim(0, max(values.max() * 1.2, 1))
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)

        if len(values) == 1:
            ax.set_ylim(-1, 1)

        finish(fig)

        explanation = (
            "Volatility measures the variability of returns."
            if metric.value == "volatility"
            else "Maximum drawdown measures the largest "
                 "historical decline from a previous peak. "
                 "The chart displays the magnitude of the loss."
        )

        display(HTML(f"""
        <div style="
            background:#EDF4F7;
            padding:16px;
            border-radius:8px;
            line-height:1.8;
        ">
            <b>Highest risk:</b>
            {all_values.idxmax()} ({all_values.max():.1f}%)<br>

            <b>Lowest risk:</b>
            {all_values.idxmin()} ({all_values.min():.1f}%)<br>

            <b>Risk range:</b>
            {all_values.max()-all_values.min():.1f}
            percentage points across {len(all_values)} investments.

            <p style="color:#526579;margin-bottom:0">
                {explanation}
            </p>
        </div>
        """))

    controls_ui(
        [level, metric, sector, count, period],
        draw
    )



# INTERACTIVE 3: RISK AND RETURN

def tradeoff_dashboard():
    heading(
        "03 / The relationship between risk and return",
        "Examine the association between historical volatility "
        "and returns, as well as differences in risk-adjusted "
        "performance."
    )

    level = widgets.ToggleButtons(
        options=["Sectors", "Stocks"],
        value="Sectors",
        description="Compare:"
    )

    mode = widgets.ToggleButtons(
        options=["Risk-return scatter", "Sharpe ranking"],
        value="Risk-return scatter"
    )

    sector = widgets.Dropdown(
        options=["All sectors"] + list(sectors),
        value="All sectors",
        description="Sector:",
        disabled=True
    )

    period = period_widget()

    def sync_controls(change=None):
        sector.disabled = level.value == "Sectors"

        if sector.disabled:
            sector.value = "All sectors"

    level.observe(sync_controls, names="value")

    def draw():
        if level.value == "Sectors":
            data = sector_returns
        else:
            data = stock_returns

            if sector.value != "All sectors":
                selected = companies.loc[
                    companies["sector"] == sector.value,
                    "symbol"
                ]

                data = data.loc[
                    :,
                    data.columns.isin(selected)
                ]

        data = filter_period(data, period.value)

        if data.empty or len(data.columns) == 0:
            print("No investments match the selected filters.")
            return

        results = summarize_returns(data)

        if mode.value == "Risk-return scatter":
            results = results.dropna(
                subset=["volatility", "annualized_return"]
            )

            if results.empty:
                print("No valid observations are available.")
                return

            x = results["volatility"] * 100
            y = results["annualized_return"] * 100

            fig, ax = plt.subplots(figsize=(10, 6))

            if level.value == "Sectors":
                colors = [
                    TEAL if name == "Information Technology"
                    else ORANGE if name == "Energy"
                    else GRAY
                    for name in results.index
                ]

                ax.scatter(
                    x, y,
                    c=colors,
                    s=75,
                    alpha=0.9
                )

                for name in results.index:
                    ax.annotate(
                        name,
                        (x.loc[name], y.loc[name]),
                        xytext=(5, 5),
                        textcoords="offset points",
                        fontsize=8
                    )

            else:
                sector_map = companies.set_index(
                    "symbol"
                )["sector"]

                for group in sectors:
                    names = [
                        name for name in results.index
                        if sector_map.get(name) == group
                    ]

                    if not names:
                        continue

                    color = (
                        TEAL if group == "Information Technology"
                        else ORANGE if group == "Energy"
                        else palette.get(group, GRAY)
                    )

                    ax.scatter(
                        x.loc[names],
                        y.loc[names],
                        label=group,
                        color=color,
                        s=24,
                        alpha=0.65
                    )

                for name in y.nlargest(5).index:
                    ax.annotate(
                        name,
                        (x.loc[name], y.loc[name]),
                        xytext=(5, 5),
                        textcoords="offset points",
                        fontsize=9
                    )

                if sector.value == "All sectors":
                    ax.legend(
                        bbox_to_anchor=(1.02, 1),
                        loc="upper left",
                        fontsize=8
                    )

            correlation = np.nan

            if len(x) > 1 and x.nunique() > 1:
                correlation = x.corr(y)

                slope, intercept = np.polyfit(x, y, 1)

                line_x = np.linspace(
                    x.min(), x.max(), 100
                )

                ax.plot(
                    line_x,
                    slope * line_x + intercept,
                    linestyle="--",
                    color=NAVY,
                    alpha=0.65
                )

            ax.set_title(
                "Historical risk and return",
                color=NAVY,
                fontweight="bold"
            )

            ax.set_xlabel("Annualized volatility (%)")
            ax.set_ylabel("Annualized return (%)")
            ax.grid(alpha=0.2)
            ax.margins(x=0.12, y=0.15)

            finish(fig)

            if np.isfinite(correlation):
                display(HTML(f"""
                <div style="
                    background:#EDF4F7;
                    padding:16px;
                    border-radius:8px;
                ">
                    <b>Pearson correlation:</b>
                    {correlation:.3f}<br>

                    <b>Investments compared:</b>
                    {len(results)}<br><br>

                    The correlation measures the linear
                    association between volatility and returns
                    within the selected sample. It does not
                    establish a causal relationship.
                </div>
                """))

        else:
            ranked = (
                results["sharpe"]
                .replace([np.inf, -np.inf], np.nan)
                .dropna()
                .nlargest(15)
                .sort_values()
            )

            if ranked.empty:
                print("No valid Sharpe ratios are available.")
                return

            fig, ax = plt.subplots(
                figsize=(10, max(2.8, len(ranked) * 0.36 + 1.5))
            )

            colors = [
                TEAL if name == ranked.idxmax()
                else GRAY
                for name in ranked.index
            ]

            ax.barh(
                ranked.index,
                ranked.values,
                color=colors,
                height=0.58
            )

            span = max(
                ranked.max() - ranked.min(),
                abs(ranked.max()),
                abs(ranked.min()),
                0.1
            )

            for i, value in enumerate(ranked):
                offset = span * 0.015

                ax.text(
                    value + offset if value >= 0
                    else value - offset,
                    i,
                    f"{value:.2f}",
                    va="center",
                    ha="left" if value >= 0 else "right",
                    color=NAVY
                )

            ax.axvline(0, color=NAVY, linewidth=0.8)

            ax.set_xlim(
                min(0, ranked.min()) - span * 0.15,
                max(0, ranked.max()) + span * 0.2
            )

            if len(ranked) == 1:
                ax.set_ylim(-1, 1)

            ax.set_title(
                "Highest historical Sharpe ratios",
                color=NAVY,
                fontweight="bold"
            )

            ax.set_xlabel(
                "Annualized Sharpe ratio (0% risk-free rate)"
            )

            ax.grid(axis="x", alpha=0.2)
            ax.set_axisbelow(True)

            finish(fig)

            display(HTML(f"""
            <div style="
                background:#EDF4F7;
                padding:16px;
                border-radius:8px;
            ">
                <b>Highest Sharpe ratio:</b>
                {ranked.idxmax()} ({ranked.max():.2f})<br><br>

                The Sharpe ratio evaluates arithmetic excess
                return relative to volatility. A higher ratio
                indicates greater historical excess return per
                unit of volatility under the assumed
                risk-free rate of 0%.
            </div>
            """))

    controls_ui(
        [level, mode, sector, period],
        draw
    )



# INTERACTIVE 4: SECTOR ROTATION

def rotation_dashboard():
    heading(
        "04 / Annual sector performance",
        "Identify changes in sector leadership and "
        "compare gains and losses across calendar years."
    )

    selection = widgets.SelectMultiple(
        options=sectors,
        value=tuple(sectors),
        description="Sectors:",
        rows=6,
        layout=widgets.Layout(width="95%")
    )

    period = period_widget()

    order = widgets.Dropdown(
        options=[
            "Alphabetical",
            "Highest average annual return",
            "Highest latest-year return"
        ],
        description="Sort:"
    )

    def draw():
        if not selection.value:
            print("Select at least one sector.")
            return

        data = filter_period(
            sector_returns[list(selection.value)],
            period.value
        )

        annual = annual_returns(data).T * 100

        if order.value == "Highest average annual return":
            annual = annual.loc[
                annual.mean(axis=1).sort_values(
                    ascending=False
                ).index
            ]

        elif order.value == "Highest latest-year return":
            annual = annual.sort_values(
                annual.columns[-1],
                ascending=False
            )

        fig, ax = plt.subplots(
            figsize=(10, max(3.5, len(annual) * 0.45 + 1))
        )

        sns.heatmap(
            annual,
            annot=True,
            fmt=".1f",
            cmap="RdBu",
            center=0,
            vmin=-70,
            vmax=70,
            linewidths=0.5,
            cbar_kws={"label": "Annual return (%)"},
            ax=ax
        )

        ax.set_title("Annual sector returns (%)")
        ax.set_xlabel("Calendar year")
        ax.set_ylabel("")
        ax.tick_params(axis="y", rotation=0)
        finish(fig)

    controls_ui(
        [selection, period, order], draw
    )


# INTERACTIVE 5: SECTOR CORRELATION

def correlation_dashboard():
    heading(
        "05 / Intersector correlations",
        "Examine the extent to which sectors historically moved "
        "in tandem with one another."
    )

    selection = widgets.SelectMultiple(
        options=sectors,
        value=tuple(sectors),
        description="Sectors:",
        rows=6,
        layout=widgets.Layout(width="95%")
    )

    period = period_widget()

    def draw():
        if len(selection.value) < 2:
            print("Select at least two sectors.")
            return

        data = filter_period(
            sector_returns[list(selection.value)],
            period.value
        )

        matrix = data.corr()

        fig, ax = plt.subplots(figsize=(10, 8))

        sns.heatmap(
            matrix,
            annot=True,
            fmt=".2f",
            cmap="RdBu",
            center=0,
            vmin=-1,
            vmax=1,
            square=True,
            linewidths=0.5,
            cbar_kws={"label": "Pearson correlation"},
            ax=ax
        )

        ax.set_title("Daily sector return correlations")
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.tick_params(axis="x", rotation=45)
        ax.tick_params(axis="y", rotation=0)
        plt.setp(ax.get_xticklabels(), ha="right")
        finish(fig)

        pairs = matrix.where(
            np.triu(
                np.ones(matrix.shape, dtype=bool),
                k=1
            )
        ).stack()

        high = pairs.idxmax()
        low = pairs.idxmin()

        display(HTML(
            f"<b>Most similar:</b> {high[0]} and {high[1]}"
            f" ({pairs.max():.3f})<br>"
            f"<b>Least similar:</b> {low[0]} and {low[1]}"
            f" ({pairs.min():.3f})"
        ))

    controls_ui(
        [selection, period], draw
    )
