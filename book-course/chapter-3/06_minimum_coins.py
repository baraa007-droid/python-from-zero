# Chapter 3.4 - minimum number of coins (largest first: // and %)
amount = float(input("Enter amount (e.g. 11.56): "))
remaining = int(amount * 100)
dollars = remaining // 100;  remaining %= 100
quarters = remaining // 25;  remaining %= 25
dimes = remaining // 10;     remaining %= 10
nickels = remaining // 5;    pennies = remaining % 5
print(dollars, quarters, dimes, nickels, pennies)
