import pandas as pd
import numpy as np

from src.logger import get_logger

logger = get_logger()

# Оптимизация: выбор цены при котором revenue -> max
def optimize_price(model, grid, row, features):

    best_price = row['price_rub']
    best_rev = -np.inf

    for price in grid:

        r = row.copy()
        r['price_rub'] = price

        X = pd.DataFrame([r])[features]
        pred = model.predict(X)[0]

        new_bookings = max(0, pred - row['demand'])
        revenue = price * new_bookings

        if revenue > best_rev:
            best_rev = revenue
            best_price = price

    return best_price, best_rev


def run_optimization(df, model, features, grid):

    results = []

    df_unique = df.loc[df.groupby('date')['date_record'].idxmax()]

    for _, row in df_unique.iterrows():

        X_default = pd.DataFrame([row])[features]
        pred_default = model.predict(X_default)[0]

        new_default = max(0, pred_default - row['demand'])
        revenue_default = row['price_rub'] * new_default

        best_price, best_rev = optimize_price(model, grid, row, features)

        results.append({
            "date": row["date"],

            "price": best_price,
            "revenue": best_rev,

            "price_default": row["price_rub"],
            "revenue_default": revenue_default
        })
    df_result = pd.DataFrame(results)

    logger.info("\n%s", df_result.head())

    return df_result

