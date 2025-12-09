import pandas as pd
import json

def create_dashboard_data():
    """
    Reads the hotel booking data from a CSV file, processes it, and
    generates a single JSON file for the BI dashboard.
    """
    try:
        df = pd.read_csv('hotel_booking_data.csv')
    except FileNotFoundError:
        print("Error: 'hotel_booking_data.csv' not found. Please ensure the data file is in the same directory.")
        return

    # --- Data Cleaning and Preparation ---
    # Create a proper datetime column for filtering
    df['arrival_date'] = pd.to_datetime(
        df['arrival_date_year'].astype(str) + '-' +
        df['arrival_month_num'].astype(str) + '-' +
        df['arrival_date_day_of_month'].astype(str),
        errors='coerce'
    )
    df.dropna(subset=['arrival_date'], inplace=True)

    # --- 1. Overall Metrics ---
    overall_metrics = {
        'total_bookings': int(len(df)),
        'total_revenue': float(df['revenue'].sum()),
        'average_adr': float(df['adr'].mean()),
        'occupancy_rate': float((df['is_canceled'] == 0).sum() / len(df) * 100),
        'cancellation_rate': float((df['is_canceled'] == 1).sum() / len(df) * 100),
        'repeat_guest_rate': float((df['is_repeated_guest'] == 1).sum() / len(df) * 100),
        'average_satisfaction': float(df['customer_satisfaction'].mean())
    }

    # --- 2. Revenue by Hotel Type ---
    revenue_by_hotel_df = df.groupby('hotel').agg(
        total_revenue=('revenue', 'sum'),
        booking_count=('hotel', 'count'),
        avg_adr=('adr', 'mean'),
        avg_satisfaction=('customer_satisfaction', 'mean'),
        cancellation_rate=('is_canceled', lambda x: x.mean() * 100)
    ).reset_index()
    revenue_by_hotel = {
        row['hotel']: {
            'total_revenue': row['total_revenue'],
            'booking_count': row['booking_count'],
            'avg_adr': row['avg_adr'],
            'avg_satisfaction': row['avg_satisfaction'],
            'cancellation_rate': row['cancellation_rate']
        } for index, row in revenue_by_hotel_df.iterrows()
    }


    # --- 3. Churn Distribution ---
    churn_distribution = {
        'high_risk': int((df['churn_probability'] > 0.75).sum()),
        'medium_risk': int(((df['churn_probability'] > 0.5) & (df['churn_probability'] <= 0.75)).sum()),
        'low_risk': int((df['churn_probability'] <= 0.5).sum())
    }

    # --- 4. Room Revenue ---
    room_revenue = df.groupby('reserved_room_type')['revenue'].sum().nlargest(5).reset_index().to_dict('records')

    # --- 5. Market Segments ---
    market_segments = df['market_segment'].value_counts(normalize=True).nlargest(5).reset_index()
    market_segments.columns = ['segment', 'percentage']
    market_segments['percentage'] *= 100
    market_segments = market_segments.to_dict('records')

    # --- 6. Booking Sources ---
    booking_sources = df['distribution_channel'].value_counts().nlargest(3).reset_index()
    booking_sources.columns = ['source', 'bookings']
    booking_sources = booking_sources.to_dict('records')

    # --- 7. Seasonal Revenue ---
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    df['arrival_date_month_short'] = df['arrival_date'].dt.strftime('%b')
    seasonal_revenue_df = df.groupby('arrival_date_month_short')['revenue'].sum().reindex(month_order, fill_value=0).reset_index()
    seasonal_revenue_df.columns = ['month', 'revenue']
    seasonal_revenue = seasonal_revenue_df.to_dict('records')

    # --- 8. Country Performance ---
    country_performance = df.groupby('country')['revenue'].sum().nlargest(8).reset_index().to_dict('records')

    # --- 9. Satisfaction Trends ---
    satisfaction_trends_df = df.groupby(['arrival_date_month_short', 'hotel'])['customer_satisfaction'].mean().unstack().reindex(month_order).reset_index()
    satisfaction_trends_df.columns = ['month', 'City Hotel', 'Resort Hotel']
    satisfaction_trends = satisfaction_trends_df.to_dict('records')
    
    # --- 10. Daily Performance (Crucial for Interactive Filters) ---
    daily_performance_df = df.groupby(['arrival_date', 'hotel']).agg(
        revenue=('revenue', 'sum')
    ).reset_index()
    daily_performance = [
        {
            'date': row['arrival_date'].strftime('%Y-%m-%d'),
            'hotel': row['hotel'],
            'revenue': row['revenue']
        }
        for index, row in daily_performance_df.iterrows()
    ]

    # --- Consolidate all data into a single dictionary ---
    dashboard_data = {
        'overall_metrics': overall_metrics,
        'revenue_by_hotel': revenue_by_hotel,
        'churn_distribution': churn_distribution,
        'room_revenue': room_revenue,
        'market_segments': market_segments,
        'booking_sources': booking_sources,
        'seasonal_revenue': seasonal_revenue,
        'country_performance': country_performance,
        'satisfaction_trends': satisfaction_trends,
        'daily_performance': daily_performance
    }

    # --- Save the consolidated data to a single JSON file ---
    with open('dashboard_data.json', 'w') as f:
        json.dump(dashboard_data, f, indent=4)

    print("✅ `dashboard_data.json` has been successfully created and is ready for your dashboard.")

if __name__ == '__main__':
    create_dashboard_data()