import plotly.express as px
import pandas as pd

# Load the data
df = pd.read_csv('hotel_booking_data.csv')

# Create room revenue data
room_revenue = df.groupby('reserved_room_type')['revenue'].sum().reset_index()

# Create bar chart
fig = px.bar(room_revenue, x='reserved_room_type', y='revenue', title='Revenue by Room Type')
fig.show()