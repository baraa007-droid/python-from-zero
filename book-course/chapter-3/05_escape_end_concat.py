# Chapter 3.3 - escape sequences, end=, str(), concatenation
print("Line1\nLine2")
print("A\tB")
print("AAA", end=' ')
print("BBB", end='')
print("CCC", end='***')
print("DDD", end='***')
print()                                   # AAA BBBCCC***DDD***
print(str(3) + str(4))                    # 34
print("Chapter " + str(3))                # Chapter 3
