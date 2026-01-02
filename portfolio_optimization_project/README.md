Portfolio Optimization Using Python:

--Project Overview

This project implements an end‑to‑end portfolio analytics and optimization system using Python.
It demonstrates how quantitative finance techniques can be applied to construct, optimize, and evaluate stock portfolios using real market data.

--The project covers the full workflow:

Data collection
Data cleaning
Risk & return analysis
Portfolio construction
Portfolio optimization
Backtesting and validation against a benchmark

--Objectives
Analyze historical stock market data
Measure risk and return of individual stocks
Construct portfolios using modern portfolio theory

Optimize portfolios for:
Minimum volatility
Maximum Sharpe ratio

Compare performance against a market benchmark

--Data Source
Stock price data: Yahoo Finance (via yfinance)
Price used: Close
Frequency: Daily
Benchmark: NIFTY 50 / Market Index

Raw data is stored separately and never modified directly.

--Project Structure

Portfolio_Optimization_Project/
│
├── data/
│   ├── raw_prices.csv
│   └── processed_returns.csv
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_analysis.ipynb
│   ├── 04_performance_metrics.ipynb
│   ├── 05_portfolio_construction.ipynb
│   ├── 06_portfolio_optimization.ipynb
│
├── utils/
│   ├── metrics.py
│   └── optimization.py
│
├── outputs/
│   ├── plots/
│   └── reports/
│
├── README.md
└── requirements.txt

--Methodology
1️) Data Collection
Historical stock prices are downloaded using yfinance
Data is stored as raw CSV files for reproducibility

2️) Data Cleaning & Processing
Missing values handled
Daily percentage returns calculated
Cleaned datasets saved for analysis

3️) Exploratory Data Analysis (EDA)
Price trend visualization
Return distributions
Rolling volatility analysis
Correlation heatmaps to assess diversification

4️) Performance Metrics
Calculated for individual stocks and portfolios:
CAGR (Compound Annual Growth Rate)
Annualized Volatility
Sharpe Ratio
Maximum Drawdown

5️) Portfolio Construction
Equal‑weight portfolio created as a baseline
Portfolio returns and risk metrics calculated
Performance compared with benchmark

6️) Portfolio Optimization
Using Modern Portfolio Theory:
Efficient Frontier simulated
Minimum Volatility Portfolio
Maximum Sharpe Ratio Portfolio

Constraints applied:
Fully invested portfolio (weights sum to 1)
Long‑only positions (no short selling)

7️) Backtesting & Validation
Data split into training and testing periods
Optimization performed on training data
Performance evaluated on unseen test data

Portfolio compared against benchmark using:
Wealth curves
Risk metrics
Drawdown analysis

--Key Results
Optimized portfolios achieved better risk‑adjusted returns than equal‑weight portfolios
Sharpe‑optimized portfolio outperformed the benchmark during the test period
Drawdown analysis revealed improved downside risk control

(Exact results available in outputs/reports/)

--Tools & Libraries Used
Python
NumPy
Pandas
Matplotlib
Seaborn
SciPy
yfinance

--Skills Demonstrated
Financial data analysis
Portfolio theory & optimization
Risk management
Python programming
Clean project structuring
Quantitative finance concepts

-- Future Enhancements
Transaction cost modeling
Periodic rebalancing
Factor‑based portfolios
Monte Carlo simulations
Interactive dashboard (Streamlit)

--Author
Sanyam Yadav
MBA (Finance & Analytics)
Project focused on quantitative finance and portfolio analytics.