# This is a Python app for a stock portfolio analysis. 
# It allows users to input their stock holdings, track their performance, 
# and visualize their portfolio over time.
# BASE_URL= https://bharatstockapi.com/
# X-API-Key= bsk_live_axXC3lCypV2QxocEg53Q3HHVaI0Bf8lajxS5RnmMh4U

import requests
import pandas as pd
from dotenv import load_dotenv
import os

import portfolio_data

load_dotenv(dotenv_path=".venv/.env")

#loads portfolio data from google sheets
portfolio_data = portfolio_data.PortfolioData()
print(portfolio_data.fetch_portfolio_data())


BASE_URL= "https://bharatstockapi.com/"
X_API_KEY= os.environ.get("X-API-KEY")

headers = {
    "X-API-KEY": X_API_KEY}

#response = requests.get(BASE_URL + "v1/stock", headers=headers)


