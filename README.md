Hotel Dynamic Pricing (Demo)
Description

This is a demo version of a hotel dynamic pricing system.

The project is simplified and built for demonstration purposes. It shows the general approach but is not a production-ready solution.

Idea

The system simulates a revenue manager workflow:

Predict final bookings
Iterate over possible prices
Select the price that maximizes expected revenue
Important limitations
Data

In real systems:

data comes from PMS and channel managers
historical bookings, pickup dynamics and influence of competitors  are used

In this project:

data is synthetically generated (data_generator.py)
it does not represent real user behavior
Simplifications

The following are intentionally not implemented:

real data ingestion (APIs, databases)
booking dynamics (pickup curves are simplified)
business constraints (rate limits, parity, etc.)
multi-room-category optimization
real channel manager integration (stub only)
How it works
Model

LightGBM is used to predict:

final_bookings — total demand by check-in date

Features:

price (price_rub)
day of week
days until check-in
holiday flag
current demand (via occupied rooms)
Optimization

For each date:

a grid of prices is evaluated
demand is predicted for each price
revenue is calculated:
revenue = price * (predicted_bookings - current_demand)
the price with maximum revenue is selected
Integration (stub)

In real systems:

prices are sent to a channel manager (e.g. TravelLine, SiteMinder)

In this project:

a stub function (channel_manager.py) is used
it only logs the results
Project structure
hotel-pricing-ml/
│
├── data/
│   └── sample_data.csv
│
├── src/
│   ├── data_generator.py
│   ├── train.py
│   ├── optimize.py
│   ├── channel_manager.py
│   ├── logger.py
│   ├── plot_results.py
│
├── logs/
│
├── run.py
├── .gitignore
├── requirements.txt
└── README.md
Run
pip install -r requirements.txt
python run.py
Output

After running:

data/input.csv — optimized prices and revenue
logs/app.log — pipeline logs
Possible improvements
integrate real PMS / channel manager data
model booking dynamics
introduce pricing constraints
optimize multiple room categories
move to more advanced methods 