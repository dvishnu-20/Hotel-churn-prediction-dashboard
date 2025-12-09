import plotly.graph_objects as go
import pandas as pd

# Load the data
df = pd.read_csv('hotel_booking_data.csv')

# Create a pivot table for the heatmap data
heatmap_data = df.groupby(['hotel', 'arrival_date_month'])['customer_satisfaction'].mean().unstack()

# Get the month order
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
heatmap_data = heatmap_data[month_order]

# Create the heatmap
fig = go.Figure(data=go.Heatmap(
                   z=heatmap_data.values,
                   x=heatmap_data.columns,
                   y=heatmap_data.index,
                   colorscale='Viridis'))

fig.update_layout(
    title='Customer Satisfaction by Hotel and Month',
    xaxis_nticks=36)

fig.show()