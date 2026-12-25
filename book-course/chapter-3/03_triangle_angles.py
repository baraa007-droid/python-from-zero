# Chapter 3.2 - angles of a triangle from three points
import math

x1, y1, x2, y2, x3, y3 = 1, 1, 6.5, 1, 6.5, 2.5
a = math.sqrt((x2 - x3) ** 2 + (y2 - y3) ** 2)
b = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)
c = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
A = math.degrees(math.acos((a * a - b * b - c * c) / (-2 * b * c)))
B = math.degrees(math.acos((b * b - a * a - c * c) / (-2 * a * c)))
C = math.degrees(math.acos((c * c - b * b - a * a) / (-2 * a * b)))
print(round(A, 2), round(B, 2), round(C, 2))  # 15.26 90.0 74.74
