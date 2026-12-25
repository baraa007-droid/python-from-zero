# Chapter 3 mini project - formatted store invoice
name = "  baraa  "
price = 120
discount = 0.15
final = price * (1 - discount)
print("Customer:", name.strip().upper())  # Customer: BARAA
print("Total:", format(final, ".2f"))     # Total: 102.00
print("Discount:", format(discount, ".0%"))  # Discount: 15%
