# Stock Price Forecasting Using Twitter Sentiment and Financial Data

## Project Overview

This project investigates the use of data analytics techniques to explore whether social media sentiment can provide additional signals for stock price forecasting when combined with traditional financial time-series data.

The study focuses on five major technology companies:

- Apple (AAPL)
- Amazon (AMZN)
- Facebook / Meta (FB)
- Netflix (NFLX)
- Tesla (TSLA)

The project integrates **Big Data technologies, time-series analysis, sentiment analysis, and machine learning models** to evaluate different approaches for forecasting stock prices.

---

# Data Sources

Two primary datasets were used.

## Financial Market Data

Source: **Yahoo Finance**

Features include:

- Daily closing prices
- Trading volume
- Historical stock price trends
- Time-series financial indicators

## Social Media Data

Tweets mentioning the selected companies were collected and processed using **sentiment analysis**.

The analysis classified tweets into:

- Positive sentiment
- Negative sentiment
- Neutral sentiment

These sentiment indicators were used as additional features in the forecasting models.

---

# Big Data Architecture

The project integrates structured and unstructured datasets using a distributed Big Data framework.

Technologies used:

- **MySQL** for structured financial market data
- **MongoDB** for unstructured tweet data
- **Apache Spark** for large-scale data processing

This architecture supports efficient handling of heterogeneous datasets commonly encountered in financial analytics pipelines.

---

# Database Performance Analysis

A benchmark test was conducted using **Yahoo Cloud Serving Benchmark (YCSB)** workloads to compare database performance.

### Throughput

- MongoDB: **856 operations/sec**
- MySQL: **91 operations/sec**

MongoDB achieved approximately **9× higher throughput** when processing unstructured tweet data.

### Execution Time (Workload A)

- MongoDB: **1168 ms**
- MySQL: **10887 ms**

MongoDB completed the workload roughly **9 times faster**.

### Latency

Average latency:

- MongoDB: **9412 µs**
- MySQL: **9713 µs**

99th percentile latency:

- MongoDB: **9415 µs**
- MySQL: **35007 µs**

These results highlight the advantage of **NoSQL databases when managing large-scale unstructured datasets** such as social media streams.

---

# Exploratory Data Analysis

Several time-series analysis techniques were applied to understand the underlying patterns in the stock price data.

Methods included:

- Time-series visualization
- Trend and seasonality analysis
- Data decomposition
- Autocorrelation analysis

Both **additive and multiplicative decomposition models** were evaluated, with multiplicative decomposition producing lower residual errors.

To prepare the data for predictive modeling, stationarity was achieved using **first-order differencing**, enabling the application of statistical forecasting models such as ARIMA.

---

# Forecasting Models

Two forecasting approaches were implemented.

## ARIMA Model

The **AutoRegressive Integrated Moving Average (ARIMA)** model was used as a baseline statistical model for time-series forecasting.

Evaluation metric:

- Root Mean Squared Error (RMSE)

---

## LSTM Neural Network

A **Long Short-Term Memory (LSTM)** deep learning model was implemented to capture temporal dependencies in stock price data.

Model tuning included:

- Number of hidden layers
- Number of neurons
- Learning rate
- Batch size

Model performance was evaluated using:

- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)
- R² Score

---

# Model Performance

The LSTM model demonstrated strong predictive performance for short-term forecasts.

### 1-Day Forecast

- AAPL: **R² = 0.974**
- AMZN: **R² = 0.968**
- TSLA: **R² = 0.978**

These results indicate that the model explains **over 96–97% of the variance** in short-term stock price movements.

### 3-Day Forecast

- AAPL: **R² = 0.948**
- AMZN: **R² = 0.940**
- TSLA: **R² = 0.955**

### 7-Day Forecast

- AAPL: **R² = 0.901**
- AMZN: **R² = 0.889**
- TSLA: **R² = 0.918**

Model accuracy decreases as the forecasting horizon increases due to higher uncertainty in financial markets.

---

# Key Findings

1. **Short-term predictions achieved the highest accuracy**, with R² values above **0.96** for 1-day forecasts.

2. **Prediction accuracy declines as the forecasting horizon increases**, with R² decreasing to approximately **0.89–0.92 for 7-day forecasts**.

3. **Big Data technologies enable efficient processing of heterogeneous data sources**, combining financial datasets and large-scale social media streams.

4. **MongoDB significantly outperformed MySQL in handling unstructured data workloads**, achieving approximately **9× higher throughput** in benchmark tests.

5. The integration of **financial data and sentiment indicators provides a framework for exploring how external information sources may contribute to financial forecasting models.**

---

# Conclusion

This project demonstrates the application of multiple **data analytics methodologies and technologies** within a unified financial forecasting pipeline.

The study integrates **structured financial time-series data and unstructured social media sentiment data**, supported by a scalable Big Data architecture using **MongoDB, MySQL, and Apache Spark**. Performance benchmarking showed that MongoDB achieved **856 operations per second compared to 91 operations per second for MySQL**, highlighting the importance of selecting appropriate database technologies when managing large-scale unstructured datasets.

From a modelling perspective, both **statistical and deep learning approaches** were implemented. The LSTM model produced strong short-term forecasting results, achieving **R² values between 0.968 and 0.978 for 1-day predictions**, while predictive accuracy declined to approximately **0.89–0.92 for 7-day forecasts**, reflecting the increasing uncertainty of longer-term financial predictions.

Overall, the project illustrates how **Big Data infrastructure, time-series modelling, sentiment analysis, and machine learning algorithms** can be combined to build a comprehensive analytical framework for financial data analysis. The results highlight the importance of integrating multiple data sources and analytical techniques when developing predictive models in complex data-driven environments.
