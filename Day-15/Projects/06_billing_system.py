n = int(input("Number of products: "))
total = 0

for i in range(1, n + 1):
    price = float(input(f"Product {i} price: "))

    while price < 0:
        price = float(input("Enter valid price: "))

    total += price

if total < 1000:
    discount = 0
elif total < 5000:
    discount = total * 0.10
else:
    discount = total * 0.20

amount = total - discount
gst = amount * 0.18
final_bill = amount + gst

print("Total Purchase:", total)
print("Discount:", discount)
print("GST:", gst)
print("Final Bill:", final_bill)

