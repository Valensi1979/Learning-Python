
"""Write a new file called transactions.py — 
a simple loop that goes through a hardcoded list of payment amounts, 
prints each one, and flags anything over €1,000 as "review required."""
def main():
    
    #This is the transactions dictionary defined by Claude
    transactions = [
    {"id": "tx_001", "amount": 250, "currency": "EUR", "merchant": "Amazon"},
    {"id": "tx_002", "amount": 1500, "currency": "EUR", "merchant": "Apple"},
    {"id": "tx_003", "amount": 85, "currency": "EUR", "merchant": "Mercadona"},
    {"id": "tx_004", "amount": 2200, "currency": "EUR", "merchant": "Booking.com"},
    {"id": "tx_005", "amount": 45, "currency": "EUR", "merchant": "Glovo"},
    {"id": "tx_006", "amount": 1100, "currency": "EUR", "merchant": "El Corte Ingles"},
    {"id": "tx_007", "amount": 300, "currency": "EUR", "merchant": "Zara"},
    ]

    # for loop to identify transactions above 1000 EUR and flag them as review required
    # for transactions under 1000 EUR we mark them as OK
    # fine but not great solution because it mutates the dictionary
    for transaction in transactions:
        if transaction["amount"] > 1000:
            transaction["treatment"] = "Review Required"
        else: 
            transaction["treatment"] = "OK"
    print(transactions)
    
if __name__ == '__main__':
    main()

   