print("Calculation of Shop Bill:")

ProductName = input("ProductName = ")
ProductQuantity = int(input("ProductQuantity = "))
ProductPrice = float(input("ProductPrice ="))

GrossAmount = ProductQuantity * ProductPrice
VatAmount = float(GrossAmount * 0.13)
GrandTotal = float(GrossAmount + VatAmount)

print("Details of the Bill:")
print(f"ProductName is:{ProductName}"),
print(f"ProductQuantity is:{ProductQuantity}"),
print(f"ProductPrice is:{ProductPrice}"),
print(f"VatAmount is:{VatAmount}"),
print(f"GrandTotal is:{GrandTotal}")

