# Chapter 3.3 - strings, characters, ord and chr
letter = 'A'
message = "Good morning"
print(letter, message)
print(ord('a'), ord('A'))                 # 97 65
print(chr(98), chr(65))                   # b A
print(chr(ord('A') + 3))                  # D
print(chr(ord('h') - 32))                 # H (lower/upper differ by 32)
