import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import ipywidgets as widgets
import numpy as np
import pandas as pd

from src import dashboard as d
from src.analysis import calculate_metrics

# Test financial calculations.
r = pd.Series([0.10, -0.10])

m = calculate_metrics(r)

assert np.isclose(m["cumulative_return"], -0.01)
assert np.isclose(m["max_drawdown"], -0.10)
assert m["volatility"] > 0

print("PASS: Financial calculations")

assert d.stock_returns.shape == (1507, 481)
assert d.sector_returns.shape == (1507, 11)
assert not d.stock_returns.isna().any().any()
assert not d.sector_returns.isna().any().any()

print("PASS: Dataset integrity")

# Generate static charts for presentation use.
def save_chart(function, filename):
    original = d.finish

    def save(fig):
        fig.tight_layout()
        fig.savefig(
            filename,
            dpi=220,
            bbox_inches="tight",
            facecolor="white"
        )
        plt.close(fig)

    d.finish = save

    try:
        function()
    finally:
        d.finish = original

save_chart(
    d.static_performance,
    "figures/sector_performance.png"
)

save_chart(
    d.static_tradeoff,
    "figures/risk_return.png"
)

save_chart(
    d.static_rotation,
    "figures/sector_rotation.png"
)

print("PASS: Three static charts generated")

# Test interactive chart callbacks.
d.display = lambda *args, **kwargs: None
d.finish = lambda fig: plt.close(fig)

tested = 0

def test_controls(controls, callback):
    global tested

    callback()
    tested += 1

    for control in controls:
        if getattr(control, 'disabled', False):
            continue
        original = control.value

        if isinstance(control, widgets.SelectionRangeSlider):
            control.value = (2022, 2023)

        elif isinstance(control, widgets.SelectMultiple):
            control.value = tuple(control.value[:2])

        elif isinstance(control, widgets.IntSlider):
            control.value = control.min

        elif isinstance(
            control,
            (widgets.ToggleButtons, widgets.Dropdown)
        ):
            if len(control.options) > 1:
                control.index = 1

        callback()
        tested += 1

        control.value = original

    callback()
    tested += 1

d.controls_ui = test_controls

for function in [
    d.performance_dashboard,
    d.risk_dashboard,
    d.tradeoff_dashboard,
    d.rotation_dashboard,
    d.correlation_dashboard
]:
    function()
    print("PASS:", function.__name__)

print("Interactive callback executions:", tested)
print("ALL DASHBOARD TESTS PASSED")
