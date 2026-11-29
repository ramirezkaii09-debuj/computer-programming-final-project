# ==========================================
# SARI-SARI STORE MAGIC CALCULATOR
# ==========================================

products = {
    1: ("Coca-Cola 1.5L", 85.00),
    2: ("Coca-Cola 500ml", 25.00),
    3: ("Sprite 1.5L", 85.00),
    4: ("Sprite 500ml", 25.00),
    5: ("Sting 330ml", 25.00),
    6: ("Gin Bilog 350ml", 75.00),
    7: ("Kwatro (4x4) 350ml", 65.00),
    8: ("Wilkins Water 500ml", 15.00),
    9: ("Piattos Cheese", 35.00),
    10: ("Chippy", 18.00),
    11: ("Mang Juan", 20.00),
    12: ("Nova", 22.00),
    13: ("Chicharon (small)", 20.00),
    14: ("SkyFlakes", 10.00),
    15: ("Cloud 9", 10.00),
    16: ("Candy", 2.00),
    17: ("Lucky Me Pancit Canton", 18.00),
    18: ("Lucky Me Instant Noodles", 15.00),
    19: ("Milo Sachet", 12.00),
    20: ("Coffee 3-in-1", 12.00),
    21: ("Bear Brand Sachet", 15.00),
    22: ("Sunsilk Shampoo Sachet", 7.00),
    23: ("Head & Shoulders Sachet", 8.00),
    24: ("Safeguard Soap Small", 9.00),
    25: ("Safeguard Soap Regular", 28.00),
    26: ("Colgate Toothpaste Sachet", 7.00),
    27: ("Tide Sachet", 10.00),
    28: ("Surf Sachet", 8.00),
    29: ("Downy Sachet", 8.00),
    30: ("Joy Dishwashing Sachet", 12.00),
    31: ("Cooking Oil (250ml)", 35.00),
    32: ("Soy Sauce (small)", 12.00),
    33: ("Vinegar (small)", 11.00),
    34: ("Sibuyas (per piece)", 10.00),
    35: ("Bawang (per bulb)", 10.00)
}

# Records unpaid transactions during the game
utang_records = []


# ==========================================
# DISPLAY PRODUCTS
# ==========================================

def display_products():

    print("\n============== PRODUCT LIST ==============")
    print(f"{'No.':<5}{'Product':<30}{'Price':>10}")
    print("-----------------------------------------")

    for number, (name, price) in products.items():
        print(f"{number:<5}{name:<30}PHP {price:>7.2f}")

    print("=========================================")


# ==========================================
# INPUT VALIDATION
# ==========================================

def get_integer(prompt):

    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print("Enter a number greater than zero.")

        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_payment(total):

    while True:
        try:
            payment = float(input("Customer payment (PHP): "))

            if payment < 0:
                print("Invalid payment.")

            elif payment < total:
                print("Insufficient payment!")
                print(f"Amount lacking: PHP {total - payment:.2f}")

            else:
                return payment

        except ValueError:
            print("Invalid input. Enter a valid amount.")


# ==========================================
# CASHIER MACHINE
# ==========================================

def open_cashier():

    global utang_records

    cart = {}

    print("\n=========================================")
    print("           CASHIER MACHINE")
    print("=========================================")

    display_products()

    while True:

        print("\nEnter item number to select product.")
        print("0 - Finish ordering")

        try:
            item_number = int(input("Item number: "))

        except ValueError:
            print("Invalid input.")
            continue

        if item_number == 0:
            break

        if item_number not in products:
            print("Product not found.")
            continue

        item_name, price = products[item_number]

        quantity = get_integer("Quantity: ")

        subtotal = price * quantity

        if item_number in cart:
            cart[item_number]["quantity"] += quantity
            cart[item_number]["subtotal"] += subtotal

        else:
            cart[item_number] = {
                "name": item_name,
                "price": price,
                "quantity": quantity,
                "subtotal": subtotal
            }

        print("\nItem added to cart!")
        print(f"Product: {item_name}")
        print(f"Price: PHP {price:.2f}")
        print(f"Quantity: {quantity}")
        print(f"Subtotal: PHP {subtotal:.2f}")


    # ==========================================
    # RECEIPT
    # ==========================================

    if not cart:
        print("\nNo items purchased.")
        return

    print("\n=========================================")
    print("                 RECEIPT")
    print("=========================================")

    print(f"{'Product':<27}{'Qty':>5}{'Subtotal':>12}")
    print("-----------------------------------------")

    total = 0

    for item in cart.values():

        print(
            f"{item['name']:<27}"
            f"{item['quantity']:>5}"
            f"{item['subtotal']:>12.2f}"
        )

        total += item["subtotal"]

    print("-----------------------------------------")
    print(f"{'TOTAL AMOUNT:':<32}PHP {total:>8.2f}")
    print("=========================================")


    # ==========================================
    # PAYMENT OPTIONS
    # ==========================================

    while True:

        print("\n========== PAYMENT OPTION ==========")
        print("1. Bayad (Cash)")
        print("2. Utang")
        choice = input("Choose payment option (1-2): ").strip()

        if choice == "1":

            payment = get_payment(total)
            change = payment - total

            print("\n=========================================")
            print("              TRANSACTION")
            print("=========================================")
            print(f"Total amount: PHP {total:.2f}")
            print(f"Payment:      PHP {payment:.2f}")
            print(f"Change:       PHP {change:.2f}")
            print("Payment status: PAID")
            print("=========================================")
            print("Transaction completed!")
            print("Thank you! Please come again!")
            print("=========================================")

            break

        elif choice == "2":

            customer_name = input("Customer name: ").strip()

            if customer_name == "":
                customer_name = "Unnamed Customer"

            utang_records.append({
                "name": customer_name,
                "amount": total
            })

            print("\n=========================================")
            print("             UTANG RECEIPT")
            print("=========================================")
            print(f"Customer:     {customer_name}")
            print(f"Total amount: PHP {total:.2f}")
            print("Payment:      PHP 0.00")
            print(f"Balance owed: PHP {total:.2f}")
            print("Payment status: UNPAID")
            print("=========================================")
            print("Transaction recorded as UTANG.")
            print("Magbayad po kapag may pambayad!")
            print("=========================================")

            break

        else:
            print("Invalid choice. Please choose 1 or 2.")


# ==========================================
# DISPLAY UTANG RECORDS
# ==========================================

def display_utang():

    print("\n============== UTANG RECORDS ==============")

    if not utang_records:
        print("No unpaid transactions recorded.")
        print("==========================================")
        return

    total_utang = 0

    for index, record in enumerate(utang_records, start=1):

        print(f"{index}. Customer: {record['name']}")
        print(f"   Amount: PHP {record['amount']:.2f}")

        total_utang += record["amount"]

    print("------------------------------------------")
    print(f"TOTAL UNPAID: PHP {total_utang:.2f}")
    print("==========================================")


# ==========================================
# HOW TO PLAY
# ==========================================

def how_to_play():

    print("\n============= HOW TO PLAY =============")
    print("1. Select Start Cashier.")
    print("2. Enter the item number.")
    print("3. Enter the quantity of the item.")
    print("4. The machine automatically calculates")
    print("   the subtotal for every product.")
    print("5. Select more products if needed.")
    print("6. Enter 0 to finish ordering.")
    print("7. The machine displays the receipt.")
    print("8. Choose Bayad or Utang.")
    print("9. For Bayad, enter the payment amount.")
    print("10. The machine calculates the change.")
    print("11. For Utang, enter the customer's name.")
    print("12. The unpaid amount is recorded.")
    print("=======================================")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    print("=========================================")
    print("       SARI-SARI STORE CASHIER")
    print("         MAGIC CALCULATOR")
    print("=========================================")

    while True:

        print("\n============= MAIN MENU =============")
        print("1. Start Cashier")
        print("2. View Products")
        print("3. How to Play")
        print("4. View Utang Records")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            open_cashier()

        elif choice == "2":
            display_products()

        elif choice == "3":
            how_to_play()

        elif choice == "4":
            display_utang()

        elif choice == "5":
            print("\nStore closed!")
            print("Thank you for playing!")
            break

        else:
            print("Invalid choice. Please choose 1-5.")


# ==========================================
# RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()