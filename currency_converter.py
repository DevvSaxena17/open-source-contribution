# currency_converter.py
import requests

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.exchangerate.host/convert?from={from_currency}&to={to_currency}&amount={amount}"
    data = requests.get(url).json()
    return data["result"]

print("10 USD in INR:", convert_currency(10, "USD", "INR"))
