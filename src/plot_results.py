import matplotlib.pyplot as plt
import pandas as pd


def plot_revenue_comparison(path="data/input.csv"):

    df = pd.read_csv(path)

    # суммарная выручка
    total_default = df["revenue_default"].sum()
    total_optimized = df["revenue"].sum()

    labels = ["Default", "Optimized"]
    values = [total_default, total_optimized]

    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)

    plt.title("Revenue Comparison: Before vs After Optimization")
    plt.ylabel("Revenue")

    for i, v in enumerate(values):
        plt.text(i, v, f"{int(v)}", ha='center', va='bottom')

    plt.show()