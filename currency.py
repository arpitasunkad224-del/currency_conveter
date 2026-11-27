EXCHANGE_RATE = 98


def inr_to_usd(inr):
    return inr / EXCHANGE_RATE


if __name__ == "__main__":
    rupees = float(input("Enter amount in INR: "))

    dollars = inr_to_usd(rupees)

    print("\n----- Currency Conversion -----")
    print("Indian Rupees: Rs.", rupees)
    print("US Dollars: $", round(dollars, 2))