print("College Canteen Order Queue")

orders = []

while True:
    try:
        n = int(input("Enter the number of orders: "))
        if n < 0:
            print("Please enter a whole number.")
            continue
        break
    except ValueError:
        print("Please enter a whole number.")

for i in range(n):
    order = input("Enter order: ")
    if order.strip().lower() in ("sandwich", "tea", "burger"):
        orders.append(order)
        print("Order is available.")
    else:
        print(f"{order} is not available.")

print("Orders:", orders)

if orders:
    completed_order = orders.pop(0)
    print("Completed order:", completed_order)
else:
    print("No orders available.")

print("Remaining orders:", orders)