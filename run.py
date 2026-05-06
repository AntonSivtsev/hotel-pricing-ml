import pandas as pd

from src.train import (
    data_preprocessing,
    separate_category,
    split_data,
    split_dataset,
    learning
)

from src.data_generator import generate_data
from src.optimize import run_optimization
from src.plot_results import plot_revenue_comparison
from src.logger import get_logger
from src.channel_manager import send_to_channel_manager

GENERATE_DATA = True

def main():

    logger = get_logger()

    if GENERATE_DATA:
        logger.info("Generating data...")
        df = generate_data()
        df.to_csv("data/sample_data.csv", index=False)
    else:
        logger.info("Loading data...")
        df = pd.read_csv("data/sample_data.csv")

    

    logger.info("Preprocessing...")
    df = data_preprocessing(df)
    df = separate_category(df, category='Standart room')

    logger.info("Splitting data...")
    train, test = split_data(df)

    X_train, X_val, y_train, y_val = split_dataset(train)

    logger.info("Training model...")
    model, features, grid = learning(X_train, X_val, y_train, y_val)

    logger.info("Running optimization...")
    result = run_optimization(test, model, features, grid)

    result.to_csv("data/input.csv", index=False)

    plot_revenue_comparison()

    logger.info("Sending prices to channel manager...")
    send_to_channel_manager(result)

    logger.info("Done.")


if __name__ == "__main__":
    main()
