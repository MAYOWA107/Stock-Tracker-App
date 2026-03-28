from django.shortcuts import render
from django.http import HttpResponse
import yfinance as yf
import time
import queue
from threading import Thread


US_TICKERS = [
    # Big Tech
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "META",
    "NVDA",
    # EV / Growth
    "TSLA",
    "RIVN",
    "LCID",
    # Finance
    "JPM",
    "BAC",
    "WFC",
    "GS",
    # Consumer
    "KO",
    "PEP",
    "MCD",
    "NKE",
    "SBUX",
    # Retail / E-commerce
    "WMT",
    "TGT",
    "COST",
    # Entertainment / Media
    "NFLX",
    "DIS",
    # Healthcare
    "JNJ",
    "PFE",
    "MRK",
    # Industrial
    "BA",
    "CAT",
    "GE",
    # Others
    "AMD",
    "INTC",
    "PYPL",
    "UBER",
    "LYFT",
]


def stock_picker(request):
    return render(request, "stock_app/stock_picker.html", {"stock_pickers": US_TICKERS})


def stock_tracker(request):
    data = {}
    stock_pickers = request.GET.getlist("stockpicker")
    print(stock_pickers)
    if not stock_pickers:
        return HttpResponse("Error occured!! Nothing is selected")
    for picker in stock_pickers:
        if picker not in US_TICKERS:
            return HttpResponse("Error occured!! Cant find details for the entries")
    start = time.time()
    for stock in stock_pickers:
        ticker = yf.Ticker(stock)
        store_details = ticker.history(period="5y")
        # store_details ---> table

        if (
            not store_details.empty
        ):  # checking if the table is not empty. If empty, API fails
            latest = store_details.tail(1).iloc[0]
            # getting the last row using tail

            data[stock] = {
                "date": latest.name,
                "close": round(latest["Close"], 2),
                "high": round(latest["High"], 2),
                "low": round(latest["Low"], 2),
            }

    end = time.time()
    time_taken = end - start
    print(time_taken)

    print(data)
    return render(request, "stock_app/stock_tracker.html", {"data": data})
