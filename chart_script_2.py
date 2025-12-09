import plotly.graph_objects as go
import pandas as pd

# Load the data
df = pd.read_csv('hotel_booking_data.csv')

# Data from the provided JSON
seasonal_revenue = df.groupby('arrival_date_month')['revenue'].sum().reset_index()

# Create the line chart
fig = go.Figure(data=go.Scatter(x=seasonal_revenue['arrival_date_month'], y=seasonal_revenue['revenue'], mode='lines+markers'))

fig.update_layout(
    title='Monthly Revenue Trends',
    xaxis_title='Month',
    yaxis_title='Revenue')

fig.show()