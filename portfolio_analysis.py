
def plot_portfolio_performance(start_date, end_date, portfolio_price_history, benchmarking_data):
    """
    Plots the portfolio performance against the benchmarking data.
    
    Args:
        portfolio_price_history (list): List of dictionaries containing stock price history.
        benchmarking_data (dict): Dictionary containing benchmarking data.
    """
    import matplotlib.pyplot as plt
    import pandas as pd
    from io import BytesIO
    import matplotlib

    #tells matplotlib NOT to create a new window for showing image
    matplotlib.use("Agg")

    # Create a DataFrame for benchmarking data
    benchmark_df = pd.DataFrame(benchmarking_data)
    benchmark_df['trade_date']= pd.to_datetime(benchmark_df['trade_date'], format="%Y-%m-%d")
    benchmark_df.set_index("trade_date")
    
    # Create a DataFrame for portfolio performance
    portfolio_df = pd.DataFrame()
    portfolio_df["trade_date"] = benchmark_df["trade_date"]

    for share in portfolio_price_history:
        portfolio_df[share["symbol"]]= [price["closing_price"]*share["quantity"] for price in share["prices"]]

#     portfolio_df["trade_date"]= pd.date_range(
#     start=start_date,
#     periods=len(portfolio_df),
#     freq="D"
# )   

  
    # Calculate DAILY total portfolio value over time
    portfolio_df['daily_portfolio_value'] = portfolio_df.drop(columns=["trade_date"]).sum(axis=1)

    print(portfolio_df)

       
    # Plotting
    
    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Create a secondary Y-axis
    ax2 = ax1.twinx()

    # Plot portfolio values on the primary Y-axis
    ax1.plot(
        portfolio_df['trade_date'],
        portfolio_df['daily_portfolio_value'],
        label='Portfolio Value',
        color='blue'
    )

    # Plot benchmark values on the secondary Y-axis
    ax2.plot(
        benchmark_df['trade_date'],
        benchmark_df['closing_price'],
        label='Benchmark (NIFTY 50)',
        color='orange'
    )

    # Set labels
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Portfolio Value', color='blue')
    ax2.set_ylabel('NIFTY 50 Closing Price', color='orange')

    # Set title
    ax1.set_title('Portfolio Performance vs Benchmark')

    # Display legends
    ax1.legend(loc='upper left')
    ax2.legend(loc='upper right')

    # Improve layout
    plt.tight_layout()

    # Convert plot into an image
    img = BytesIO()
    fig.savefig(img, format="png")

    # Close figure to release memory
    plt.close(fig)

    # return image to main
    return img