# Question: Stock Price Management System

# Write a Python program to manage stock prices using a dictionary and lists. The program should allow the user to view stock data and add new stock prices.
# Initial Dataset
# The program should begin with the following stock price data:

# Stock Ticker	Prices
# INFO	600, 630, 620
# RIL	1430, 1490, 1567
# MTL	234, 180, 160

# Each stock ticker is the key and the value is a list of stock prices.
# Program Requirements
# Print All Stock Data
# Display each stock ticker.
# Show the list of its prices.
# Calculate and display the average price of that stock using the statistics module.
# Round the average to two decimal places.
# Example Output:
# info ==> [600, 630, 620] ==> avg: 616.67
# ril ==> [1430, 1490, 1567] ==> avg: 1495.67
# Add a Stock Price
# Ask the user to enter a stock ticker.
# Ask the user to enter the price of the stock.
# If the stock already exists, append the new price to its list.
# If the stock does not exist, create a new entry with that price.
# Main Program
# Ask the user to choose an operation:
# print, add, or amend
# If the user enters:
# print → display all stock data.
# add → add a new stock price.
# any other input → show "Unsupported operation".

import statistics
stock_data = {
    "INFO": [600, 630, 620],
    "RIL": [1430, 1490, 1567],
    "MTL": [234, 180, 160]
}
def print_stock_data():
    for stock, prices in stock_data.items():
        avg_price = statistics.mean(prices)
        print(f"{stock} ==> {prices} ==> avg: {avg_price:.2f}") 

def add_stock_price():
    stock = input("Enter the stock ticker: ")
    price = float(input("Enter the stock price: "))
    if stock in stock_data:
        stock_data[stock].append(price)
        print(f"Price {price} added to stock {stock}.")
    else:
        stock_data[stock] = [price]
        print(f"Stock {stock} created with price {price}.")
        
def main():
    operation = input("Choose an operation (print, add): ")
    if operation == "print":
        print_stock_data()
    elif operation == "add":
        add_stock_price()
        print_stock_data()
    else:
        print("Unsupported operation.")
        
if __name__ == "__main__":
    main()
    