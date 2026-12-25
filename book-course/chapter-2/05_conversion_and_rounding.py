# Chapter 2 - int() truncates, round() rounds (half to even)
print(int(5.6), round(5.6))              # 5 6
print(round(4.5), round(5.5))            # 4 6
tax = 197.55 * 0.06
print(int(tax * 100) / 100)              # 11.85
