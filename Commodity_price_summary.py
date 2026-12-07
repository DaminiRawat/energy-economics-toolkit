def commodity_price_summary(commodity, prices):
    """
    Generate a commodity price summary.

    Parameters:
        commodity (str): Commodity name.
        prices (list): List of commodity prices.

    Returns:
        dict: Summary statistics.
    """

    if not prices:
        raise ValueError("Price list cannot be empty.")

    average_price = sum(prices) / len(prices)
    min_price = min(prices)
    max_price = max(prices)

    price_change = prices[-1] - prices[0]

    if prices[0] != 0:
        percentage_change = (price_change / prices[0]) * 100
    else:
        percentage_change = None

    return {
        "commodity": commodity,
        "starting_price": prices[0],
        "latest_price": prices[-1],
        "average_price": round(average_price, 2),
        "minimum_price": min_price,
        "maximum_price": max_price,
        "price_change": round(price_change, 2),
        "percentage_change": (
            round(percentage_change, 2)
            if percentage_change is not None else None
        )
    }


# Example usage
oil_prices = [75.50, 77.20, 76.80, 79.10, 80.50]

summary = commodity_price_summary("Crude Oil", oil_prices)

for key, value in summary.items():
    print(f"{key}: {value}")
