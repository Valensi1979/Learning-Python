""" Write a new file called transactions.py — 
a simple loop that goes through a hardcoded list of payment amounts, 
prints each one, and flags anything over €1,000 as "review required.
Expected output
tx_001 | Amazon | 250 EUR — OK
tx_002 | Apple | 1500 EUR — FLAG FOR REVIEW
"""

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
    # creates a treatment variable to do not alter the dictionary. This is a best practice.
    # flagged is the variable to count the number of transaction requiring a treatment
    flagged = 0
    for transaction in transactions:
        if transaction["amount"] > 1000:
            treatment = "Review Required"
            flagged += 1
        else: 
            treatment = "OK"
        print(f"{transaction['id']} | {transaction['merchant']} | {transaction['amount']} EUR - {treatment}")
     
    print(f"\n{flagged} of {len(transactions)} transactions flagged for review")

if __name__ == '__main__':
    main()