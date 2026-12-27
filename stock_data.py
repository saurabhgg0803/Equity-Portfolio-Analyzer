from dotenv import load_dotenv
import os
import requests

load_dotenv(dotenv_path=".venv/.env")


#API URLS for bharatstockapi.com
BASE_URL= "https://bharatstockapi.com/v1/"
STOCKS_URL= BASE_URL + "stocks/{SYMBOL}/"
PRICE_HISTORY_URL= STOCKS_URL + "prices?from={START_DATE}&to={END_DATE}&page=1&page_size=500&exchange=NSE"

INDEX_URL= BASE_URL + "indices/{INDEX}/prices?from={START_DATE}&to={END_DATE}&page=1&page_size=500"

#API Key for bharatstockapi.com
X_API_KEY= os.environ.get("X-API-KEY")
headers = {
    "X-API-KEY": X_API_KEY}

class StockPriceHistory:
    #has attributes symbol, start_date, end_date, prices data history for the stock symbol from start_date to end_date
    def __init__(self, symbol, start_date, end_date):
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.prices = [dict(trade_date=str, closing_price=float)]

    #fetch stock price history from bharatstockapi.com
    def fetch_price_history(self):
        try:
            response = requests.get(PRICE_HISTORY_URL.format(SYMBOL=self.symbol, START_DATE=self.start_date, END_DATE=self.end_date), headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching stock data for {self.symbol}: {e}")
        else:
            prices_history_result = response.json()
            prices_history_data = prices_history_result.get("data", []) 
            #self.prices = [{price_data.get('trade_date'): price_data.get('close')} for price_data in prices_history_data]
            self.prices = [{'trade_date': price_data.get('trade_date'), 'closing_price': price_data.get('close')} for price_data in prices_history_data]
            #print(f"Stock Prices for {self.symbol}: {self.prices}")


class BenchmarkingData:
    #has attributes start_date, end_date, benchmarking data history for the NIFTY 50 index from start_date to end_date
    def __init__(self, symbol, start_date, end_date):
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.index_data = []

    #fetch benchmarking data from bharatstockapi.com
    def fetch_benchmarking_data(self):
        try:
            response = requests.get(INDEX_URL.format(INDEX="NIFTY 50", START_DATE=self.start_date, END_DATE=self.end_date), headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching benchmarking data: {e}")
        else:
            benchmarking_result = response.json()
            benchmarking_data_result = benchmarking_result.get("data", [])
            self.index_data = [{'trade_date': benchmark_data.get('trade_date'), 'closing_price': benchmark_data.get('close')} for benchmark_data in benchmarking_data_result]
            #print(f"Benchmarking Data for NIFTY 50: {self.index_data}")
