# This is a Python app for a stock portfolio analysis. 
# It allows users to input their stock holdings, track their performance, 
# and visualize their portfolio over time.
# BASE_URL= https://bharatstockapi.com/

import requests
import pandas as pd
from dotenv import load_dotenv
import os

from flask import Flask, jsonify, \
    render_template, request, send_file, Response
import portfolio_data
import stock_data
import portfolio_db_management
import portfolio_analysis

load_dotenv(dotenv_path=".venv/.env")

#implementing Flask app
app = Flask(__name__)

# app home page
@app.route("/")
def home():
    return render_template("index.html")

# HTTP GET - Read ALL the stocks in the portfolio
@app.get("/all")
def get_all_stocks():
    stocks = portfolio_db_management.read_portfolio_from_db()
    return jsonify(stocks=[stock.to_dict() for stock in stocks])

# HTTP GET - search for a specific stock by symbol
@app.get("/search")
def search_stocks():
    query_stock = request.args.get("symbol")
    #print(f"queried stock: {query_stock}")
    stock = portfolio_db_management.read_stock_from_db(query_stock)
    if stock:
        return jsonify(stock.to_dict())
    else:
        return jsonify(error={"Not Found": "Sorry, we don't have this stock in the portfolio"}), 404
    
#HTTP POST - add a new stock to the portfolio
@app.route("/add",methods=["POST"])
def add_stock():
    symbol = request.args.get("symbol")
    name = request.args.get("name")
    quantity = request.args.get("quantity")
    avg_cost = request.args.get("avg_cost")
    posted_stock= portfolio_db_management.add_stock_to_db(symbol, name, quantity, avg_cost)
    if posted_stock:
        return jsonify(response={"success": "Successfully added the new cafe."}), 200
    else:
        return jsonify(error={"failure": "Sorry, error during save to database"}), 404

# HTTP PUT/PATCH - Update stock quanity and avg. cost
@app.route("/update-stock/<string:symbol>", methods=["PUT", "PATCH"])
def update_stock(symbol):
    new_quantity = request.args.get("quantity")
    new_avg_cost = request.args.get("avg_cost")
    if request.method == "PUT" or request.method == "PATCH":
        response = portfolio_db_management.update_stock_to_db(symbol,new_quantity, new_avg_cost)
        
        if response==200:
            return jsonify(response={"success": "Successfully updated the quanity and cost."}), 200
        else:
            return jsonify(error={"Not Found": "Sorry a cafe with that id was not found in the database."}), 404


# HTTP DELETE - Delete stock from Portfolio
@app.route("/delete-stock/<string:symbol>", methods=["DELETE"])
def delete_cafe(symbol):
    api_key = request.headers.get("API-KEY")
    if api_key == "TopSecretAPIKey":
        response = portfolio_db_management.delete_stock_from_db(symbol)
        if response==200:
                        return jsonify(response={"success": "Successfully deleted the stock from the portfolio."}), 200
        else:
            return jsonify(error={"Not Found": "Sorry a stock with that symbol was not found in the database."}), 404
    else:
        return jsonify(error={"Forbidden": "Sorry, that's not allowed. Make sure you have the correct api_key."}), 403


@app.route("/upload-portfolio", methods=["POST"])
def upload_portfolio():
    #loads portfolio data from google sheets
    #portfolio data is a list of dictionaries with keys: symbol, name, quantity, avg_cost
    my_portfolio = portfolio_data.PortfolioData()
    my_portfolio.fetch_portfolio_data()

    #Save portfolio data to SQLite database
    response = portfolio_db_management.save_portfolio_to_db(my_portfolio.portfolio)
    if response==200:
        return jsonify(response={"success": "Successfully uploaded portfolio to the database."}), 200
    else:
        return jsonify(error={"failure": "Sorry, commit to the database failed."}), 404
    

@app.route("/portfolio-tracking")
def portfolio_tracking():
    # read portfolio data from SQLite database 
    stocks = portfolio_db_management.read_portfolio_from_db()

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

    img = portfolio_analysis.plot_portfolio_performance(START_DATE, END_DATE, portfolio_price_history, benchmarking_data.index_data)

    return Response(
            img.getvalue(),
            mimetype="image/png",
            headers={"Cache-Control": "no-store"}
        )
    
    # response = send_file(img, mimetype="image/png")
    # response.headers["Cache-Control"] = "no-store"
    # return response


if __name__ == '__main__':
    app.run(debug=True)
