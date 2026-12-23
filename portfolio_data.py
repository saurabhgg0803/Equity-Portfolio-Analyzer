#loads portfolio data from google sheets

import requests
from google_sheets import fetch_google_data as fetch_google_data


class PortfolioData:
    def __init__(self):
        self.portfolio = []

    def fetch_portfolio_data(self):
        values = fetch_google_data()
        print(f"Fetched portfolio data from Google Sheets: {values} ")

        if not values or len(values) < 2:
            self.portfolio = []
            return self.portfolio

        headers = [str(header).strip() for header in values[0]]
        if not headers:
            self.portfolio = []
            return self.portfolio

        for row in values[1:]:
            if not row:
                continue
            self.portfolio.append(dict(zip(headers, row)))

        return self.portfolio
