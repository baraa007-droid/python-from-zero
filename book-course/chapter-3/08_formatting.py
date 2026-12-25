# Chapter 3.6 - formatting numbers and strings (result is always str)
print(format(57.467657, "10.2f"))         #      57.47
print(format(57.467657, "10.2e"))         #   5.75e+01
print(format(0.53457, "10.2%"))           #     53.46%
print(format(57.467657, "<10.2f"))        # 57.47 (left-justified)
print(format(59832, "10d"), format(59832, "10x"), format(45, "5b"))
print(format("Welcome to Python", ">20s"))
