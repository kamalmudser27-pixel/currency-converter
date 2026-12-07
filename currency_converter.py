"""Currency converter.

Converts an amount between currencies using fixed example exchange rates.
The rates are just for practice — real rates change every day.

Run with: python currency_converter.py
"""

# Example rates: how much 1 USD is worth in each currency.
RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "AED": 3.67,
    "SAR": 3.75,
    "MYR": 4.47,
    "EGP": 48.5,
    "TRY": 34.0,
}


def convert(amount, from_currency, to_currency):
    """Convert amount from one currency to another via USD."""
    in_usd = amount / RATES[from_currency]
    return in_usd * RATES[to_currency]


def main():
    print("Currency converter (example rates)")
    print("Supported currencies:", ", ".join(sorted(RATES)))

    from_currency = input("From currency (e.g. USD): ").strip().upper()
    to_currency = input("To currency (e.g. EUR): ").strip().upper()

    if from_currency not in RATES or to_currency not in RATES:
        print("Sorry, one of those currencies is not supported.")
        return

    try:
        amount = float(input("Amount: ").strip())
    except ValueError:
        print("Please enter a number for the amount.")
        return

    result = convert(amount, from_currency, to_currency)
    print(f"\n{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")


if __name__ == "__main__":
    main()
