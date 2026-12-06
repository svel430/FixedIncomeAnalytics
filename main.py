import pandas as pd 
from pathlib import Path
import matplotlib.pyplot as plt


# LOAD DATA

data = pd.read_csv("data/feds200628.csv", skiprows=9, parse_dates=["Date"], na_values=["NA"])

# zero-coupon yields for maturities 1–30 yrs
yield_columns = [f"SVENY{year:02d}" for year in range(1, 31)]
yields = (
    data.set_index("Date")[yield_columns]
    .sort_index()
    .loc["2000-01-01":]
    .apply(pd.to_numeric, errors="coerce")
    .dropna()
)

yields.columns = range(1, 31)
yields.columns.name = "Maturity"
yields = yields / 100

print("Observations:", len(yields))
print(yields[[2, 10, 30]].tail())



# PLOT YIELD CURVE

curve = yields.iloc[-1]
curve_date = yields.index[-1]

Path("results").mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(curve.index, curve.values * 100, marker="o", markersize=3)

maturities = [2, 10, 30]
ax.scatter(
    maturities,
    curve.loc[maturities] * 100,
    color="red",
    zorder=3,
    label="Portfolio maturities",
)

ax.set(
    title=f"Treasury Zero-Coupon Yield Curve — {curve_date:%Y-%m-%d}",
    xlabel="Maturity (years)",
    ylabel="Yield (%)",
)

ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("results/yield_curve.png", dpi=200)
plt.close(fig)

print("\nSaved results/yield_curve.png")