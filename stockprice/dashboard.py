import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Metrics Calculated
def calculate_metrics(data):
    valid_rows = data[['Close_1', 'Close_3', 'Close_7', 'Predicted_Close_1D', 'Predicted_Close_3D', 'Predicted_Close_7D']].dropna()

    mse_1D = round(mean_squared_error(valid_rows['Close_1'], valid_rows['Predicted_Close_1D']), 3)
    mae_1D = round(mean_absolute_error(valid_rows['Close_1'], valid_rows['Predicted_Close_1D']), 3)
    rmse_1D = round(np.sqrt(mse_1D), 3)
    r2_1D = round(r2_score(valid_rows['Close_1'], valid_rows['Predicted_Close_1D']), 3)

    mse_3D = round(mean_squared_error(valid_rows['Close_3'], valid_rows['Predicted_Close_3D']), 3)
    mae_3D = round(mean_absolute_error(valid_rows['Close_3'], valid_rows['Predicted_Close_3D']), 3)
    rmse_3D = round(np.sqrt(mse_3D), 3)
    r2_3D = round(r2_score(valid_rows['Close_3'], valid_rows['Predicted_Close_3D']), 3)

    mse_7D = round(mean_squared_error(valid_rows['Close_7'], valid_rows['Predicted_Close_7D']), 3)
    mae_7D = round(mean_absolute_error(valid_rows['Close_7'], valid_rows['Predicted_Close_7D']), 3)
    rmse_7D = round(np.sqrt(mse_7D), 3)
    r2_7D = round(r2_score(valid_rows['Close_7'], valid_rows['Predicted_Close_7D']), 3)

    metrics = {
        'MSE_1D': mse_1D,
        'MAE_1D': mae_1D,
        'RMSE_1D': rmse_1D,
        'R2_1D': r2_1D,
        'MSE_3D': mse_3D,
        'MAE_3D': mae_3D,
        'RMSE_3D': rmse_3D,
        'R2_3D': r2_3D,
        'MSE_7D': mse_7D,
        'MAE_7D': mae_7D,
        'RMSE_7D': rmse_7D,
        'R2_7D': r2_7D
    }

    return metrics

# Load the data 
data_all_tickers = pd.read_csv('data_all_tickers.csv')

# Create a list of tickers
tickers = data_all_tickers['ticker'].unique()

# Streamlit Interface
st.title("Stock Prediction Dashboard")

# Select ticker
ticker = st.selectbox("Select a company", tickers)

# Filter the data for the selected company
data_ticker = data_all_tickers[data_all_tickers['ticker'] == ticker]

# Show prediction metrics
st.subheader(f"Prediction Metrics for {ticker}")

# Calculate the metrics using the function
metrics = calculate_metrics(data_ticker)

# Display the metrics in a readable format
st.write("### Metrics for 1D, 3D, and 7D predictions")
for metric, value in metrics.items():
    st.write(f"{metric}: {value}")

# Plot the predictions
st.subheader("Predictions vs Real Graph")

# Plot the real values and the predictions
fig, ax = plt.subplots(figsize=(14, 7))

ax.plot(data_ticker['Date'], data_ticker['Close'], label='Actual Close Price', color='blue', alpha=0.7)
ax.plot(data_ticker['Date'], data_ticker['Predicted_Close_1D'], label='1D Prediction', color='green', linestyle='--')
ax.plot(data_ticker['Date'], data_ticker['Predicted_Close_3D'], label='3D Prediction', color='orange', linestyle='--')
ax.plot(data_ticker['Date'], data_ticker['Predicted_Close_7D'], label='7D Prediction', color='red', linestyle='--')

ax.set_title(f'Close Prediction vs Actual for {ticker}')
ax.set_xlabel('Date')
ax.set_ylabel('Close Price')
ax.legend()
ax.set_xticks(data_ticker['Date'][::10])  # Show only every 10th date (adjust as needed)
ax.set_xticklabels(data_ticker['Date'][::10], rotation=45)

st.pyplot(fig)
