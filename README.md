# أكواد سلسلة بايثون من الصفر — براء

كل أكواد السلسلة بمكان واحد. انسخ الكود وجرّبه بنفسك.

## الدرس 1: أول جملة كود
```python
print("Hello Python")
print("أهلا بايثون")
```

## الدرس 2: المتغيرات
```python
name = "Baraa"
age = 18
print(name)
print(age)
```

```python
# تغيير قيمة متغير — آخر قيمة هي اللي بتضل
x = 5
x = 10
print(x)  # 10
```

## الدرس 3: الأرقام والعمليات
```python
a = 10
b = 3
print(a + b)  # 13
print(a - b)  # 7
print(a * b)  # 30
print(a / b)  # 3.3333333333333335
print(a % b)  # 1
print(a // b) # 3
print(a ** b) # 1000
```

---
باقي الأكواد بتنضاف كل يوم مع كل درس جديد.

---
## كيف تستخدم الملف؟

1. انسخ الكود.
2. الصقه في محرر بايثون (أو على هاتفك بأي تطبيق بايثون).
3. شغّله وشوف الناتج بنفسك.

سلسلة بايثون من الصفر — درس جديد كل يوم.
تابعنا: إنستغرام وتيك توك @baraa.webdev — يوتيوب B-VNS

## الدرس 4: النصوص Strings

```python
name = "براء"
city = 'Cairo'
print(name)  # براء
print(city)  # Cairo

print("Python" + "2026")  # Python2026

age = 18
print(f"أهلاً {name}، عمرك {age}")  # أهلاً براء، عمرك 18
print(len(name))  # 4
```




## الدرس 5: المدخلات input

```python
name = input("شو اسمك؟ ")
age = int(input("كم عمرك؟ "))
print(f"أهلاً {name}، بعد 5 سنين عمرك رح يكون {age + 5}")
# إذا كتبت: براء ثم 18
# النتيجة: أهلاً براء، بعد 5 سنين عمرك رح يكون 23
```

## الدرس 6: القيم المنطقية bool

```python
is_student = True
is_raining = False
print(is_student)  # True
print(type(is_student))  # <class 'bool'>

print(5 > 3)    # True — 5 أكبر من 3
print(5 < 3)    # False — 5 مش أصغر من 3
print(5 == 5)   # True — يساوي
print(5 != 3)   # True — لا يساوي
print(10 >= 10)  # True — أكبر أو يساوي
print(2 <= 2)   # True — أصغر أو يساوي

x = 5           # خزّن 5 في x
print(x == 5)   # True — هل x يساوي 5؟
print(x == 6)   # False

age = 18
print(age >= 18)  # True — بالغ
print(age < 18)   # False

name = "براء"
print(name == "براء")  # True
print(name == "أحمد")  # False

print(True and False)  # False — لازم الشرطين صح
print(True or False)   # True — بكفي شرط واحد صح
print(not True)        # False — العكس

age = 18
has_ticket = True
print(age >= 18 and has_ticket)  # True — بقدر يدخل
```

## الدرس 7: مراجعة الأسبوع 1

```python
# مراجعة: print، المتغيرات، الأرقام، النصوص، input، و bool
print("أهلا بايثون")

name = "Baraa"
age = 19
print(name, age)          # Baraa 19

print(2 + 3 * 4)          # 14، لأن الضرب قبل الجمع
print(10 % 3)             # 1، باقي القسمة
print(10 // 3)            # 3، قسمة صحيحة
print(2 ** 3)             # 8، أس

first = "Baraa"
print(first + " learns Python")
print(f"Hello {first}")

print(5 > 3)              # True
print(5 == 5)             # True
print(5 != 5)             # False

# التمرين الشامل – حل الأسبوع 1
name = input("What is your name? ")
age = int(input("How old are you? "))

print(f"Hello {name}!")
print("Your age in 10 years:", age + 10)
print("Older than 18?", age > 18)
print("Age is even?", age % 2 == 0)
```


## الدرس 8: جملة if – الشرط

```python
x = 10
if x > 5:
    print("yes")
# Output: yes

age = 15
if age >= 18:
    print("You are an adult")
else:
    print("You are young")
# Output: You are young

score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
# Output: B
```


## الدرس 9: الشروط المتداخلة – if جوا if

```python
age = 20
has_id = True
if age >= 18:
    if has_id:
        print("allowed")  # allowed

age = 15
has_id = True
if age >= 18:
    if has_id:
        print("allowed")
    else:
        print("need id")
else:
    print("too young")  # too young

age = 20
has_id = False
if age >= 18:
    if has_id:
        print("allowed")
    else:
        print("need id")  # need id
else:
    print("too young")

username = "baraa"
password = "1234"
if username == "baraa":
    if password == "1234":
        print("Welcome!")  # Welcome!
    else:
        print("Wrong password")
else:
    print("User not found")

# Alternative with and
age = 20
has_id = True
if age >= 18 and has_id:
    print("allowed")  # allowed
```


## الدرس 10: حلقة for

```python
for i in range(3):
    print(i)
# 0
# 1
# 2

print(list(range(3)))   # [0, 1, 2]
print(list(range(5)))   # [0, 1, 2, 3, 4]

for i in range(1, 6):
    print(i)
# 1 2 3 4 5

for i in range(0, 10, 2):
    print(i)
# 0 2 4 6 8

for i in range(5, 0, -1):
    print(i)
# 5 4 3 2 1

for letter in "abc":
    print(letter)
# a
# b
# c

for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
# apple
# banana
# cherry
```

## الدرس 11: حلقة while
```python
x = 1
while x < 4:
    print(x)
    x += 1
# 1
# 2
# 3
```
- `for` لعدد مرات معروف، و`while` بتكرر طول ما الشرط صحيح.
- أخطر خطأ: تنسى تحديث المتغير جوا الحلقة فتصير حلقة لانهائية.
- `break` بتوقف الحلقة فوراً، و`continue` بتتخطى هاي المرة بس.


## الدرس 12: القوائم lists
```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])   # apple
print(fruits[-1])  # cherry
print(len(fruits)) # 3
fruits.append("mango")
print(fruits)      # ['apple', 'banana', 'cherry', 'mango']
```
- القائمة مجموعة عناصر مرتبة بين `[ ]`، والعد ببلش من صفر.
- `fruits[-1]` هي آخر عنصر، و`len` بتحسب عدد العناصر.
- للإضافة `append` بالآخر، وللحذف `remove` بالقيمة و`pop` لآخر عنصر.

## الدرس 13: القواميس dicts
```python
person = {"name": "Baraa", "age": 18}
print(person["name"])            # Baraa
print(person.get("city"))        # None
print(person.get("city", "Cairo"))  # Cairo
person["city"] = "Cairo"
print(person)  # {'name': 'Baraa', 'age': 18, 'city': 'Cairo'}
print(person.keys())    # dict_keys(['name', 'age', 'city'])
print(len(person))      # 3
```
- القاموس بخزن قيم بمفاتيح مش بأرقام ترتيب.
- المفتاح النصي لازم يكون بين علامات تنصيص.
- `get()` هي الطريقة الآمنة: بترجع `None` أو قيمة افتراضية بدل `KeyError`.

## الدرس 14: مراجعة الأسبوع الثاني + مشروع آلة حاسبة
```python
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "cannot divide by zero"
    return a / b

print(add(10, 5))  # 15
print(sub(10, 5))  # 5
print(mul(10, 5))  # 50
print(div(10, 5))  # 2.0
print(div(10, 0))  # cannot divide by zero

nums = [10, 20, 30]
for n in nums:
    if n > 15:
        print(n)
# 20
# 30
```
- الشروط للقرارات، والحلقات للتكرار بعدد معروف أو لحد شرط.
- القائمة بتجيب العنصر برقمه، والقاموس بيجيبه بمفتاحه.
- المشروع: آلة حاسبة بدوال، و`div` بتحمي من القسمة على صفر.


## الدرس 15: الدوال functions
```python
def add(a, b):
    return a + b

print(add(2, 3))  # 5
print(add(2, 3) + 1)  # 6

def greet(name):
    return "Hello " + name

print(greet("Baraa"))  # Hello Baraa
print(greet("Sara"))   # Hello Sara

def square(n):
    return n * n

print(square(4) + 1)  # 17
```
- `def` بتعرّف دالة مرة وحدة، وبتستدعيها وقت ما بدك بدل ما تعيد الكود.
- `return` بترجع قيمة تقدر تخزنها أو تستخدمها، و`print` بس بتعرضها.
- البارامترات مداخل الدالة، والقيم الفعلية هي اللي بتمررها عند الاستدعاء.
- الدالة بدون `return` بترجع `None`.


## الدرس 16: المتغيرات المحلية والعالمية
```python
x = 5

def show():
    x = 10
    print(x)  # 10

show()
print(x)  # 5

name = "Baraa"

def greet():
    print(name)  # Baraa

greet()
```
- المتغير المحلي بيعيش جوا الدالة وبس، والمتغير العالمي بيشوفه الكل.
- نفس الاسم جوا الدالة وبراها مش معناه نفس المتغير.
- `global` بتخلي الدالة تغير المتغير العالمي نفسه.

## الدرس 17: الملفات — الكتابة والقراءة
```python
with open("notes.txt", "w") as f:
    f.write("Hello Python\n")

with open("notes.txt", "r") as f:
    print(f.read())  # Hello Python

with open("notes.txt", "a") as f:
    f.write("New line\n")
```
- وضع `w` بيكتب من جديد وبيمسح القديم، ووضع `a` بيضيف لآخر الملف بدون مسح، ووضع `r` بيقرأ.
- `with` بتسكر الملف لحالها لما تخلص، و`write` ما بينزل سطر جديد لحاله — ضيف `\n` بنفسك.
- مع العربي استخدم `encoding="utf-8"` عشان الحروف تطلع صح.


## الدرس 18: معالجة الأخطاء — try/except
```python
try:
    n = int("abc")
except ValueError:
    print("not a number")

try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
print("Program continues")
```
- `try/except` بتمسك الخطأ بدل ما يوقع البرنامج، وكل `except` بتمسك نوع خطأ محدد.
- `else` بتتنفذ بس إذا ما صار خطأ، و`finally` بتتنفذ دايماً.
- ما تخبي الخطأ بـ `except:` فاضية مع `pass` — حدد النوع ورد برسالة واضحة.

## الدرس 19: المكتبات — import
```python
import math
print(math.sqrt(16))   # 4.0
print(math.ceil(4.2))   # 5
print(math.floor(4.8))  # 4
print(math.pi)          # 3.141592653589793

import random
print(random.randint(1, 10))
```
- المكتبة كود جاهز بتستورده بسطر `import` وبتستخدم دواله فوراً.
- لازم تكتب اسم المكتبة قبل الدالة، بنقطة بينهم: `math.sqrt`.
- إذا نسيت الاستيراد بيطلع `NameError` — الاستيراد أولاً، وبعدين الاستخدام.


## الدرس 20: التاريخ والوقت — datetime
```python
import datetime

today = datetime.date.today()
print(today)
print(today.strftime("%A"))

d = datetime.date(2026, 12, 28)
print(d.strftime("%d/%m/%Y"))   # 28/12/2026
print(d.strftime("%A"))         # Monday
```
- مكتبة `datetime` بتجيب التاريخ الحالي وتنسقه زي ما بدك.
- `date.today()` بترجع التاريخ الحالي، و`strftime("%A")` بترجع اسم يوم الأسبوع.
- التاريخ بيتبنى بـ `date(سنة، شهر، يوم)` — السنة أول دايماً.

## الدرس 21: مراجعة الأسبوع الثالث + مشروع برنامج مهام
```python
tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet")
    else:
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def remove_task(task):
    if task in tasks:
        tasks.remove(task)
        print(f"Removed: {task}")
    else:
        print("Task not found")

add_task("Learn Python")
add_task("Solve the exercise")
show_tasks()
remove_task("Solve the exercise")
show_tasks()
```
- المشروع بيجمع الدوال والقوائم والملفات ومعالجة الأخطاء.
- `show_tasks` بتعرض المهام مرقمة بـ `enumerate`.
- قبل حذف مهمة، تأكد إنها موجودة عشان ما يطلع `ValueError`.


## الدرس 23: الوراثة inheritance
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Woof!")

    def bark(self):
        print(f"{self.name} says: Woof!")

d = Dog("Rex")
d.eat()
d.sound()
d.bark()
```
- الابن بيرث `__init__` و `eat` من الأب بدون تكرار.
- تعديل دالة موروثة اسمه overriding، زي `sound` عند `Dog`.
- الابن بيقدر يضيف دوال جديدة، والأب ما بيرث من الابن.


## الدرس 24: المكتبات الخارجية و pip
```python
# في الطرفية أولاً:
# pip install requests

import requests

response = requests.get("https://example.com")
print(response.status_code)  # 200
print(response.ok)           # True
```
- `pip install` بينكتب بالطرفية وبيثبّت المكتبة على جهازك.
- `import` بينكتب جوا الكود وبيستورد المكتبة بعد ما تكون مثبتة.
- `status_code` رقم حالة الرد: 200 نجاح، 404 الصفحة مش موجودة.
