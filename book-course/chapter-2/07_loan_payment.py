# Chapter 2 case study - monthly loan payment
annual_rate = float(input("Annual interest rate (%): "))   # e.g. 5.75
years = int(input("Number of years: "))                   # e.g. 15
amount = float(input("Loan amount: "))                    # e.g. 250000

monthly_rate = annual_rate / 1200
monthly_payment = amount * monthly_rate / (1 - 1 / (1 + monthly_rate) ** (years * 12))
total_payment = monthly_payment * years * 12
print("Monthly payment:", int(monthly_payment * 100) / 100)
print("Total payment:", int(total_payment * 100) / 100)
