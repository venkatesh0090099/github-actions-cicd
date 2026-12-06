
def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(total, discount):
    return total - (total * discount / 100)


if __name__ == "__main__":
    price = 500
    quantity = 2

    total = calculate_total(price, quantity)
    final_amount = calculate_discount(total, 10)

    print("Employee Application")
    print("Total Amount:", total)
    print("Final Amount:", final_amount)
    print("Employee Application - Updated Version")
