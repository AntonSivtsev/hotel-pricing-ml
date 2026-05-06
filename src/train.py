import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_absolute_error

from src.logger import get_logger

logger = get_logger()

# Выбираем ценовой диапазон, шаг и фичи
min_ = 7000
max_ = 15000
step = 100

features = [
    'price_rub',
    'day_of_week',
    'days_until_checkin',
    'holiday',
    'demand',
]

grid = np.arange(min_, max_, step)

# Подготовка данных
def data_preprocessing(df):
    df = df.copy()

    df['date'] = pd.to_datetime(df['date'])
    df['holiday'] = df['holiday'].astype(int)

    df['demand'] = df['total_rooms'] - df['freeRooms']

    return df


def separate_category(df, category):
    return df[df['room_category'] == category].drop(columns=['room_category'])

# Разделение на категории
def split_data(df):

    df['date'] = pd.to_datetime(df['date']).dt.date
    df['date_record'] = pd.to_datetime(df['date_record']).dt.date

    train = df.copy()

    test = train[train['date'] >= pd.Timestamp.today().date()].sort_values(['date'])

    train = train.dropna(subset=['final_bookings'])

    test = test.drop(columns=['final_bookings'], errors='ignore')

    logger.info('split_data - done')
    return train, test
    

# Разделение данных
def split_dataset(train):
    X = train[features]
    y = train['final_bookings']
    return train_test_split(X, y, test_size=0.2, random_state=42)

# Обучение модели
def learning(X_train, X_val, y_train, y_val):

    model = LGBMRegressor(
        n_estimators=500,
        max_depth=8,
        learning_rate=0.05,
        random_state=42
    )

    model.fit(X_train, y_train)

    pred = model.predict(X_val)

    logger.info("MAE: %s", mean_absolute_error(y_val, pred))

    feature_importance = pd.DataFrame({
        'feature': model.feature_name_,
        'importance': model.feature_importances_
    }).sort_values(by='importance', ascending=False)

    logger.info(feature_importance[:3])

    return model, features, grid