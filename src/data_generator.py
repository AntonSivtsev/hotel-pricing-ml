import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_data():

    np.random.seed(42)
    random.seed(42)

    rows = []

    today = datetime.today()

    n_rows = 2000  # можешь менять

    for _ in range(n_rows):

        
        date = today + timedelta(days=random.randint(-60, 60))

        date_record = today - timedelta(days=random.randint(1, 60))

        if date_record <= date:

            days_until_checkin = (date - date_record).days

            room_category = "Standart room"

            price_rub = random.randint(7000, 15000)

            total_rooms = 6

            day_of_week = date.weekday() + 1  

            holiday = random.randint(0, 1)

            freeRooms = random.randint(0, 6)

            if date < today:
                final_bookings = random.randint(0, 6)
            else:
                final_bookings = None

            demand = total_rooms - freeRooms
            Revenue = price_rub * demand

            if demand > 0:
                adr = Revenue / demand
            else:
                adr = 0

            row = {
                "date": date.date(),
                "date_record": date_record.date(),
                "room_category": room_category,
                "price_rub": price_rub,
                "total_rooms": total_rooms,
                "day_of_week": day_of_week,
                "days_until_checkin": days_until_checkin,
                "holiday": holiday,
                "freeRooms": freeRooms,
                "final_bookings": final_bookings,
                "Revenue": Revenue,
                "adr": adr,
                "demand": demand,

                "hotel_1_price": random.randint(6000, 16000),
                "hotel_1_free": random.randint(0, 20),

                "hotel_2_price": random.randint(6000, 16000),
                "hotel_2_free": random.randint(0, 20),

                "hotel_3_price": random.randint(6000, 16000),
                "hotel_3_free": random.randint(0, 20),
            }

        rows.append(row)

    return pd.DataFrame(rows)


df = generate_data()

df.to_csv("data/sample_data.csv", index=False)