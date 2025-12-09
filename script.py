import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Create comprehensive hotel booking data based on the dataset structure found in research
# This will simulate the Kaggle hotel booking dataset structure

n_records = 5000

# Hotel types
hotels = ['City Hotel', 'Resort Hotel']

# Generate base data
data = {
    'hotel': np.random.choice(hotels, n_records),
    'is_canceled': np.random.choice([0, 1], n_records, p=[0.63, 0.37]),  # Based on research showing ~37% cancellation rate
    'lead_time': np.random.exponential(50, n_records).astype(int),
    'arrival_date_year': np.random.choice([2023, 2024, 2025], n_records, p=[0.3, 0.4, 0.3]),
    'arrival_date_month': np.random.choice(['January', 'February', 'March', 'April', 'May', 'June',
                                          'July', 'August', 'September', 'October', 'November', 'December'], n_records),
    'arrival_date_week_number': np.random.randint(1, 53, n_records),
    'arrival_date_day_of_month': np.random.randint(1, 29, n_records),
    'stays_in_weekend_nights': np.random.poisson(1, n_records),
    'stays_in_week_nights': np.random.poisson(2, n_records),
    'adults': np.random.choice([1, 2, 3, 4], n_records, p=[0.1, 0.7, 0.15, 0.05]),
    'children': np.random.choice([0, 1, 2], n_records, p=[0.8, 0.15, 0.05]),
    'babies': np.random.choice([0, 1], n_records, p=[0.95, 0.05]),
    'meal': np.random.choice(['BB', 'SC', 'HB', 'FB'], n_records, p=[0.7, 0.2, 0.08, 0.02]),
    'country': np.random.choice(['Portugal', 'United Kingdom', 'France', 'Spain', 'Germany', 
                               'Italy', 'Ireland', 'Belgium', 'Brazil', 'Netherlands', 'USA', 
                               'Austria', 'Switzerland'], n_records, 
                              p=[0.25, 0.12, 0.1, 0.08, 0.07, 0.06, 0.04, 0.04, 0.04, 0.03, 0.03, 0.07, 0.07]),
    'market_segment': np.random.choice(['Online TA', 'Offline TA/TO', 'Direct', 'Corporate', 'Groups', 'Complementary'], 
                                     n_records, p=[0.47, 0.2, 0.12, 0.08, 0.08, 0.05]),
    'distribution_channel': np.random.choice(['TA/TO', 'Direct', 'Corporate'], n_records, p=[0.8, 0.15, 0.05]),
    'is_repeated_guest': np.random.choice([0, 1], n_records, p=[0.97, 0.03]),
    'previous_cancellations': np.random.poisson(0.1, n_records),
    'previous_bookings_not_canceled': np.random.poisson(0.5, n_records),
    'reserved_room_type': np.random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'], n_records),
    'assigned_room_type': np.random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'], n_records),
    'booking_changes': np.random.poisson(0.3, n_records),
    'deposit_type': np.random.choice(['No Deposit', 'Non Refund', 'Refundable'], n_records, p=[0.88, 0.1, 0.02]),
    'days_in_waiting_list': np.random.poisson(2, n_records),
    'customer_type': np.random.choice(['Transient', 'Contract', 'Transient-Party', 'Group'], 
                                    n_records, p=[0.89, 0.04, 0.04, 0.03]),
    'adr': np.random.lognormal(4.8, 0.5, n_records),  # Average Daily Rate
    'required_car_parking_spaces': np.random.choice([0, 1], n_records, p=[0.92, 0.08]),
    'total_of_special_requests': np.random.poisson(0.6, n_records),
    'reservation_status': np.random.choice(['Check-Out', 'Canceled', 'No-Show'], n_records, p=[0.63, 0.36, 0.01])
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate additional KPIs
df['total_nights'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
df['total_guests'] = df['adults'] + df['children'] + df['babies']
df['revenue'] = df['adr'] * df['total_nights']

# Add customer satisfaction score (1-5)
df['customer_satisfaction'] = np.random.normal(4.2, 0.8, n_records)
df['customer_satisfaction'] = np.clip(df['customer_satisfaction'], 1, 5)

# Add churn prediction probability (for customers who didn't cancel)
# Higher lead time, previous cancellations, and other factors increase churn probability
churn_factors = (
    (df['lead_time'] / 365) * 0.3 +
    (df['previous_cancellations'] / 5) * 0.4 +
    (df['booking_changes'] / 10) * 0.2 +
    (df['is_repeated_guest'] == 0) * 0.1
)
df['churn_probability'] = np.clip(churn_factors + np.random.normal(0, 0.1, n_records), 0, 1)

# Add booking month number for easier sorting
month_to_num = {
    'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6,
    'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12
}
df['arrival_month_num'] = df['arrival_date_month'].map(month_to_num)

# Save the dataset
df.to_csv('hotel_booking_data.csv', index=False)

print("Hotel booking dataset created successfully!")
print(f"Dataset shape: {df.shape}")
print("\nFirst few rows:")
print(df.head())
print("\nDataset info:")
print(df.info())
print("\nBasic statistics:")
print(df.describe())