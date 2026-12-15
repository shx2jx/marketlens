from pathlib import Path
import ast
import re

path = Path("src/dashboard.py")
text = path.read_text()


def replace_function(source, name, replacement):
    tree = ast.parse(source)

    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            lines = source.splitlines(keepends=True)

            return (
                "".join(lines[:node.lineno - 1])
                + replacement.strip()
                + "\n\n"
                + "".join(lines[node.end_lineno:])
            )

    raise ValueError(f"Function not found: {name}")


# ==================================================
# 1. HEADER AND VISUAL IDENTITY
# ==================================================

text = replace_function(text, "hero", '''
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
''')


# ==================================================
# 2. INTERACTIVE SECTION HEADINGS
# ==================================================

text = replace_function(text, "heading", '''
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
''')


# ==================================================
# 3. CONTROL LAYOUT
# ==================================================

text = replace_function(text, "controls_ui", '''
def controls_ui(controls, callback):
    output = widgets.Output()

    def update(change=None):
        with output:
            clear_output(wait=True)
            callback()

    for control in controls:
        control.observe(update, names="value")

    compact = []
    rows = []

    def flush():
        if compact:
            rows.append(
                widgets.Box(
                    list(compact),
                    layout=widgets.Layout(
                        display="flex",
                        flex_flow="row wrap",
                        gap="12px",
                        width="100%"
                    )
                )
            )
            compact.clear()

    for control in controls:
        if isinstance(
            control,
            (
                widgets.SelectionRangeSlider,
                widgets.SelectMultiple
            )
        ):
            flush()

            control.layout.width = "100%"
            rows.append(control)
        else:
            compact.append(control)

    flush()

    panel = widgets.VBox(
        rows,
        layout=widgets.Layout(
            border="1px solid #DCE5ED",
            padding="16px",
            margin="0 0 15px 0",
            gap="10px",
            width="100%"
        )
    )

    display(widgets.VBox([panel, output]))
    update()
''')


# ==================================================
# 4. HISTORICAL RISK DASHBOARD
# ==================================================

text = replace_function(text, "risk_dashboard", '''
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
''')


# ==================================================
# 5. RISK-RETURN AND SHARPE DASHBOARD
# ==================================================

text = replace_function(text, "tradeoff_dashboard", '''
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
''')


# ==================================================
# 6. SECTION TITLES AND DESCRIPTIONS
# ==================================================

replacements = {
    "01 / Historical performance":
        "01 / Historical investment performance",

    "04 / Annual sector performance":
        "04 / Annual sector performance",

    "05 / Sector correlations":
        "05 / Intersector correlations",

    "Sector leadership changed sharply in 2022":
        "Energy outperformed Technology by 89 percentage points in 2022",

    "Discover which sectors historically moved ":
        "Examine the extent to which sectors historically moved ",

    "together and which behaved more independently.":
        "in tandem with one another."
}

for old, new in replacements.items():
    text = text.replace(old, new)


# ==================================================
# 7. CONSISTENT SECTOR COLORS
# ==================================================

tree = ast.parse(text)

for node in tree.body:
    if isinstance(node, ast.Assign):
        if any(
            isinstance(target, ast.Name)
            and target.id == "palette"
            for target in node.targets
        ):
            lines = text.splitlines(keepends=True)

            lines.insert(
                node.end_lineno,
                '\npalette["Information Technology"] = TEAL\n'
                'palette["Energy"] = ORANGE\n'
            )

            text = "".join(lines)
            break


# ==================================================
# 8. SAVE AND VALIDATE
# ==================================================

compile(text, str(path), "exec")
path.write_text(text)

print("Dashboard design and functionality updated.")
