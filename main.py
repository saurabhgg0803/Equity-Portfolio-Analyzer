# This is a Python app for a stock portfolio analysis. 
# It allows users to input their stock holdings, track their performance, 
# and visualize their portfolio over time.
# BASE_URL= https://bharatstockapi.com/

import requests
import pandas as pd
from dotenv import load_dotenv
import os

from sqlalchemy.orm import Session
from sqlalchemy import create_engine

import portfolio_data
import stock_data
import portfolio_tracking_db
import portfolio_analysis

load_dotenv(dotenv_path=".venv/.env")

#loads portfolio data from google sheets
#portfolio data is a list of dictionaries with keys: symbol, name, quantity, avg_cost
portfolio_data = portfolio_data.PortfolioData()
portfolio_data.fetch_portfolio_data()

#Save portfolio data to SQLite database
engine = create_engine("sqlite+pysqlite:///C:/UDEMY/PYTHON/day-96-stock-portfolio-tracker/portfolio.db", echo=True)

with Session(engine) as session:
    for stock in portfolio_data.portfolio:
        print(f"Symbol1: {stock["symbol"]}, Name: {stock["name"]}, Quantity: {stock["quantity"]}, Avg Cost: {stock["avg_cost"]}")

        new_stock = portfolio_tracking_db.Stock(
            symbol=stock.get("symbol"),
            name=stock.get("name"),
            quantity=float(stock.get("quantity", 0)),
            avg_cost=float(stock.get("avg_cost", 0))
        )
        session.add(new_stock)
    session.commit()


# read portfolio data from SQLite database 
with Session(engine) as session:
    stocks = session.query(portfolio_tracking_db.Stock).all()

# get closing prices of all the stocks in the portfolio from bharatstockapi.com
# store in a list of dictionaries with keys: symbol, name, quantity, avg_cost, prices
portfolio_price_history = []

START_DATE = "2026-06-01"
END_DATE = "2026-12-25"

for stock in stocks:
        print(f"Symbol2: {stock.symbol}, Name: {stock.name}, Quantity: {stock.quantity}, Avg Cost: {stock.avg_cost}")
        stock_price_history = stock_data.StockPriceHistory(stock.symbol, START_DATE, END_DATE)
        stock_price_history.fetch_price_history()
        portfolio_price_history.append({
            "symbol": stock.symbol,
            "name": stock.name,
            "quantity": stock.quantity,
            "avg_cost": stock.avg_cost,
            "prices": stock_price_history.prices
        })


# get benchmarking data for NIFTY 50 index from bharatstockapi.com

BENCHMARK = "NIFTY 50"
benchmarking_data = stock_data.BenchmarkingData(BENCHMARK, START_DATE, END_DATE)
benchmarking_data.fetch_benchmarking_data()

# plot the graph of daily portfolio value vs benchmark index

portfolio_analysis.plot_portfolio_performance(START_DATE, END_DATE, portfolio_price_history, benchmarking_data.index_data)