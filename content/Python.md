# 🐍 Python Bible
### *The Complete Developer Cheatsheet*

---

Core Python • Standard Library • Popular Libraries  
Best Practices • Coding Templates • Confidence Guide  
**53 Sections • 5 Parts**

---

## PART 1 — Python Core

### 1. Basics

#### Variables & Data Types

```python
# Integer, Float, String, Boolean, None
age = 25          # int
price = 9.99      # float
name = "Python"   # str
is_cool = True    # bool
nothing = None    # NoneType

# Check type
type(age)           # <class "int">
isinstance(age, int)  # True
```

#### Type Casting

```python
int("42")       # 42
float("3.14")   # 3.14
str(100)        # "100"
bool(0)         # False (0, "", [], None are falsy)
list("abc")     # ["a", "b", "c"]
```

#### F-Strings (Formatting)

```python
name, age = "Alice", 30
print(f"Name: {name}, Age: {age}")
print(f"Pi = {3.14159:.2f}")       # Pi = 3.14
print(f"Big: {1000000:,}")         # Big: 1,000,000
print(f"{"hello":>10}")            # right-align in 10 chars
```

> 💡 Use f-strings over `.format()` or `%` — they are faster and more readable.

---

### 2. Operators

| Operator | Description & Example |
|---|---|
| `+ - * /` | Add, Subtract, Multiply, Divide: `10 / 3 → 3.333` |
| `//` | Floor division: `10 // 3 → 3` |
| `%` | Modulus (remainder): `10 % 3 → 1` |
| `**` | Exponent: `2 ** 8 → 256` |
| `== !=` | Equal, Not equal: `5 == 5 → True` |
| `< > <= >=` | Comparison operators |
| `and or not` | Logical: `True and False → False` |
| `is / is not` | Identity: `x is None` |
| `in / not in` | Membership: `"a" in "cat" → True` |
| `x += 1` | Augmented assignment (also `-=`, `*=`, `/=`, `**=`) |
| `a if cond else b` | Ternary / inline if-else |

---

### 3. Strings

```python
s = "Hello, World!"

# Slicing: s[start:stop:step]
s[0:5]     # "Hello"
s[-6:]     # "World!"
s[::-1]    # reverse: "!dlroW ,olleH"

# Common Methods
s.upper()                       # "HELLO, WORLD!"
s.lower()                       # "hello, world!"
s.strip()                       # remove whitespace from both ends
s.split(", ")                   # ["Hello", "World!"]
", ".join(["a","b","c"])        # "a, b, c"
s.replace("World", "Python")    # "Hello, Python!"
s.find("World")                 # 7 (-1 if not found)
s.startswith("Hello")           # True
s.count("l")                    # 3
s.isdigit()                     # False
f" hello ".strip()              # "hello"
```

> 💡 Strings are immutable — methods return new strings, not modified originals.

---

### 4. Control Flow

```python
# if / elif / else
x = 42
if x > 100:
    print("big")
elif x > 10:
    print("medium")  # prints this
else:
    print("small")

# for loop
for i in range(5):  # 0,1,2,3,4
    print(i)

for i, val in enumerate(["a","b","c"]):
    print(i, val)  # 0 a, 1 b, 2 c

# while loop
n = 0
while n < 3:
    n += 1

# break, continue, pass
for i in range(10):
    if i == 3: continue  # skip 3
    if i == 7: break     # stop at 7
    pass                 # placeholder, does nothing
```

---

### 5. Data Structures

#### List — ordered, mutable, allows duplicates

```python
lst = [1, 2, 3, "four", True]
lst.append(5)        # add to end
lst.insert(1, 99)    # insert at index 1
lst.pop()            # remove & return last
lst.pop(0)           # remove & return index 0
lst.remove("four")   # remove by value
lst.sort()           # sort in-place
sorted(lst)          # returns new sorted list
lst.reverse()        # reverse in-place
len(lst)             # length
3 in lst             # membership check
lst[1:3]             # slicing
```

#### Tuple — ordered, immutable

```python
t = (1, 2, 3)
t[0]           # 1
a, b, c = t    # unpacking
x, *rest = (1,2,3,4)  # x=1, rest=[2,3,4]
```

#### Dictionary — key-value pairs, ordered (Python 3.7+)

```python
d = {"name": "Alice", "age": 30}
d["name"]               # "Alice"
d.get("city", "N/A")    # safe access, default "N/A"
d["city"] = "Delhi"     # add/update key
d.pop("age")            # remove key
d.keys()                # dict_keys(["name","city"])
d.values()              # dict_values([...])
d.items()               # dict_items([("name","Alice"),...])
for k, v in d.items(): print(k, v)
{**d, "extra": 1}       # merge dicts
```

#### Set — unordered, unique values

```python
s = {1, 2, 3, 2}  # {1, 2, 3} — duplicates removed
s.add(4)
s.remove(1)     # raises error if missing
s.discard(99)   # safe remove
a | b           # union
a & b           # intersection
a - b           # difference
a ^ b           # symmetric difference
```

---

### 6. Functions

```python
def greet(name, greeting="Hello"):
    """Docstring: describe your function here."""
    return f"{greeting}, {name}!"

greet("Alice")        # "Hello, Alice!"
greet("Bob", "Hi")    # "Hi, Bob!"

# *args — variable positional arguments
def total(*nums):
    return sum(nums)
total(1, 2, 3, 4)  # 10

# **kwargs — variable keyword arguments
def info(**details):
    for k, v in details.items(): print(k, v)
info(name="Alice", age=30)

# Lambda — anonymous one-liner function
square = lambda x: x ** 2
square(5)  # 25

# Higher-order functions
list(map(lambda x: x*2, [1,2,3]))       # [2,4,6]
list(filter(lambda x: x>2, [1,2,3,4]))  # [3,4]
```

---

### 7. Comprehensions

```python
# List comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]

# Dict comprehension
sq_dict = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, ...}

# Set comprehension
unique = {x % 3 for x in range(10)}  # {0, 1, 2}

# Nested comprehension
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat = [n for row in matrix for n in row]  # [1,2,3,4,5,6,7,8,9]
```

> 💡 Comprehensions are more Pythonic and often faster than for-loop equivalents.

---

### 8. File I/O

```python
# Reading a file
with open("file.txt", "r") as f:
    content = f.read()       # entire file as string
    lines = f.readlines()    # list of lines

# Writing a file
with open("file.txt", "w") as f:
    f.write("Hello!\n")

# Appending
with open("file.txt", "a") as f:
    f.write("New line\n")

# Line by line (memory efficient)
with open("big_file.txt") as f:
    for line in f:
        print(line.strip())
```

> 💡 Always use `"with open()"` — it auto-closes the file even if an error occurs.

---

### 9. Error Handling

```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except (TypeError, ValueError) as e:
    print("Type or Value error:", e)
except Exception as e:
    print("Unexpected error:", e)
else:
    print("No error occurred!")  # runs if no exception
finally:
    print("Always runs")  # cleanup code

# Raise your own exception
def divide(a, b):
    if b == 0:
        raise ValueError("b cannot be zero")
    return a / b

# Custom Exception
class AppError(Exception):
    pass

raise AppError("Something went wrong")
```

---

### 10. OOP — Object-Oriented Programming

```python
class Animal:
    species = "Unknown"  # class variable

    def __init__(self, name, age):
        self.name = name  # instance variable
        self.age = age

    def speak(self):
        return f"{self.name} makes a sound"

    def __str__(self):   # string representation
        return f"Animal({self.name}, {self.age})"

    def __repr__(self):  # developer representation
        return f"Animal(name={self.name!r}, age={self.age!r})"

# Inheritance
class Dog(Animal):
    def speak(self):  # override method
        return f"{self.name} says Woof!"

    def fetch(self):
        return f"{self.name} fetches the ball"

d = Dog("Rex", 3)
print(d.speak())          # Rex says Woof!
print(isinstance(d, Animal))  # True
```

---

### 11. Modules & Imports

```python
import math                   # import module
from math import sqrt, pi     # import specific
from math import sqrt as sq   # alias
import numpy as np            # common alias

# Your own module (mymodule.py)
from mymodule import my_function

# __name__ guard — only runs if script is executed directly
if __name__ == "__main__":
    print("Running directly!")
```

---

### 12. Built-in Functions

| Function | Description & Quick Example |
|---|---|
| `len(x)` | Length: `len([1,2,3]) → 3` |
| `range(n)` | Range: `range(5) → 0,1,2,3,4` |
| `enumerate(x)` | Index+value: `for i,v in enumerate(lst)` |
| `zip(a, b)` | Pair up: `list(zip([1,2],[3,4])) → [(1,3),(2,4)]` |
| `sorted(x)` | Sorted copy: `sorted([3,1,2]) → [1,2,3]` |
| `reversed(x)` | Reverse iter: `list(reversed([1,2,3]))` |
| `map(fn, x)` | Apply fn: `list(map(str, [1,2,3]))` |
| `filter(fn, x)` | Filter: `list(filter(None, [0,1,2]))` |
| `sum / min / max` | `sum([1,2,3])→6`, `min/max([1,2,3])→1/3` |
| `abs / round` | `abs(-5)→5`, `round(3.567, 2)→3.57` |
| `any / all` | `any([F,T])→True`, `all([T,T])→True` |
| `isinstance(x, T)` | `isinstance("hi", str) → True` |
| `int/str/list/dict` | Type constructors & conversions |

---

## PART 2 — Standard Library

### 13. os & pathlib

```python
import os
from pathlib import Path

# os — classic approach
os.getcwd()                          # current directory
os.listdir(".")                      # list files
os.makedirs("dir/sub", exist_ok=True)
os.path.join("dir", "file.txt")
os.path.exists("file.txt")          # True/False
os.path.basename("/a/b/c.txt")      # "c.txt"
os.environ.get("HOME", "/home")     # env variable

# pathlib — modern, recommended
p = Path("data/file.txt")
p.exists()          # True/False
p.parent            # Path("data")
p.name              # "file.txt"
p.stem              # "file"
p.suffix            # ".txt"
p.read_text()       # read file content
p.write_text("hi")  # write to file
list(Path(".").glob("*.py"))  # find all .py files
```

---

### 14. sys

```python
import sys

sys.argv             # ["script.py", "arg1", "arg2"]
sys.argv[1]          # first CLI argument
sys.exit(0)          # exit program (0 = success)
sys.path             # list of module search paths
sys.path.append("/my/module/dir")
sys.version          # Python version string
sys.platform         # "linux", "win32", "darwin"
sys.stdin / sys.stdout / sys.stderr
```

---

### 15. datetime

```python
from datetime import datetime, date, timedelta

now = datetime.now()   # current date + time
today = date.today()   # current date only

# Formatting
now.strftime("%Y-%m-%d %H:%M")  # "2025-06-01 14:30"

# Parsing
datetime.strptime("2025-01-15", "%Y-%m-%d")

# Arithmetic
tomorrow = today + timedelta(days=1)
delta = datetime(2025,12,31) - datetime.now()
delta.days  # days until Dec 31
```

---

### 16. re — Regular Expressions

```python
import re

text = "Phone: 987-654-3210, Email: a@b.com"

re.search(r"\d+", text)           # first match
re.findall(r"\d+", text)          # ["987","654","3210"]
re.sub(r"\d", "*", "abc123")      # "abc***"
re.split(r"\s+", "a b c")         # ["a","b","c"]

# Common patterns
r"\d+"                    # one or more digits
r"\w+"                    # word characters (letters, digits, _)
r"\s+"                    # whitespace
r"^start"                 # starts with "start"
r"end$"                   # ends with "end"
r"[a-z]+"                 # lowercase letters
r"(\d{3})-(\d{3})-(\d{4})"  # phone pattern with groups

# Compiled pattern (reuse for performance)
pattern = re.compile(r"\d+")
pattern.findall(text)
```

---

### 17. json

```python
import json

# String ↔ Python object
data = {"name": "Alice", "scores": [90, 85]}
json_str = json.dumps(data, indent=2)  # to JSON string
parsed = json.loads(json_str)          # back to dict

# File ↔ Python object
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json") as f:
    loaded = json.load(f)

# Handling non-serializable types
json.dumps({"key": set([1,2])})  # TypeError!
# Fix: convert to list first
json.dumps({"key": list(set([1,2]))})
```

---

### 18. logging

```python
import logging

# Basic setup
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()  # also print to console
    ]
)

logging.debug("Detailed info")
logging.info("General info")
logging.warning("Something unexpected")
logging.error("Something failed")
logging.critical("System is down!")

# Logger per module (best practice)
logger = logging.getLogger(__name__)
logger.info("Module-level log")
```

> 💡 Use `logging` instead of `print()` in production code — it gives level control, file output, and timestamps.

---

### 19. argparse — CLI Arguments

```python
import argparse

parser = argparse.ArgumentParser(description="My tool")
parser.add_argument("filename", help="Input file")
parser.add_argument("-o", "--output", help="Output file", default="out.txt")
parser.add_argument("-v", "--verbose", action="store_true")
parser.add_argument("-n", "--count", type=int, default=10)

args = parser.parse_args()
print(args.filename)
if args.verbose: print("Verbose mode on")

# Run: python script.py input.txt -o result.txt -v -n 5
```

---

### 20. collections

```python
from collections import Counter, defaultdict, namedtuple, deque

# Counter — count occurrences
c = Counter("banana")  # Counter({a:3, n:2, b:1})
c.most_common(2)       # [(a,3),(n,2)]

# defaultdict — dict with default value
dd = defaultdict(list)
dd["key"].append(1)    # no KeyError!

# namedtuple — tuple with named fields
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x, p.y  # 3, 4

# deque — fast append/pop from both ends
dq = deque([1, 2, 3])
dq.appendleft(0)  # [0,1,2,3]
dq.popleft()      # 0
dq.rotate(1)      # right rotate
```

---

## PART 3 — Popular Libraries

### 21. requests — HTTP Requests

```python
import requests

# GET request
r = requests.get("https://api.github.com/users/python")
r.status_code  # 200
r.json()       # parse JSON response
r.text         # raw text

# GET with params & headers
r = requests.get(
    "https://api.example.com/search",
    params={"q": "python", "limit": 10},
    headers={"Authorization": "Bearer TOKEN"}
)

# POST request
r = requests.post(
    "https://api.example.com/data",
    json={"name": "Alice", "age": 30}
)

# Error handling
r.raise_for_status()  # raises HTTPError for 4xx/5xx

# Timeout
r = requests.get(url, timeout=5)  # fail after 5 seconds
```

---

### 22. numpy — Numerical Computing

```python
import numpy as np

# Create arrays
a = np.array([1, 2, 3, 4, 5])
z = np.zeros((3, 4))         # 3x4 of zeros
o = np.ones((2, 2))
r = np.arange(0, 10, 2)      # [0,2,4,6,8]
l = np.linspace(0, 1, 5)     # 5 evenly spaced

# Operations (element-wise)
a * 2          # [2,4,6,8,10]
a + a          # [2,4,6,8,10]
np.sqrt(a)     # square root of each

# Stats
np.mean(a), np.std(a), np.sum(a)
np.min(a), np.max(a)

# Indexing & slicing
a[2]        # 3
a[1:4]      # [2,3,4]
a[a > 3]    # boolean mask: [4,5]

# 2D array
m = np.array([[1,2],[3,4]])
m.shape       # (2,2)
m.T           # transpose
m @ m         # matrix multiply
m.reshape(1,4)  # reshape
```

---

### 23. pandas — Data Analysis

```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame({"name":["Alice","Bob"], "age":[30,25]})

# Read/Write
df = pd.read_csv("data.csv")
df.to_csv("out.csv", index=False)

# Inspect
df.head(5)      # first 5 rows
df.info()       # column types, nulls
df.describe()   # basic statistics
df.shape        # (rows, cols)
df.columns      # column names

# Select
df["name"]              # single column (Series)
df[["name","age"]]      # multiple columns
df.iloc[0]              # row by index
df.loc[df.age > 25]     # filter rows

# Transform
df["age_plus"] = df["age"] + 1
df.drop("age_plus", axis=1)
df.rename(columns={"name":"Name"})
df.fillna(0)    # fill nulls
df.dropna()     # drop null rows

# Group & aggregate
df.groupby("dept")["salary"].mean()
df.sort_values("age", ascending=False)
```

---

### 24. matplotlib — Plotting

```python
import matplotlib.pyplot as plt

# Line chart
plt.plot([1,2,3,4], [1,4,9,16], label="y=x^2")
plt.xlabel("X"); plt.ylabel("Y")
plt.title("My Chart")
plt.legend()
plt.savefig("chart.png")  # save to file
plt.show()

# Bar chart
plt.bar(["A","B","C"], [10, 25, 15])

# Scatter
plt.scatter([1,2,3], [4,5,6], color="red")

# Multiple subplots
fig, axes = plt.subplots(1, 2, figsize=(10,4))
axes[0].plot([1,2,3],[1,4,9])
axes[1].bar(["A","B"],[5,10])
plt.tight_layout()
```

---

### 25. seaborn — Statistical Plots

```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")  # sample dataset
sns.histplot(df["total_bill"])                           # histogram
sns.boxplot(x="day", y="tip", data=df)
sns.scatterplot(x="total_bill", y="tip", hue="sex", data=df)
sns.heatmap(df.corr(), annot=True)  # correlation heatmap
sns.pairplot(df)                    # pairwise plots
plt.show()
```

---

### 26. scikit-learn — Machine Learning

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Scale features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict & evaluate
y_pred = model.predict(X_test)
accuracy_score(y_test, y_pred)
print(classification_report(y_test, y_pred))
```

---

### 27. BeautifulSoup — Web Scraping

```python
import requests
from bs4 import BeautifulSoup

html = requests.get("https://example.com").text
soup = BeautifulSoup(html, "html.parser")

soup.title.text               # page title
soup.find("h1").text          # first h1
soup.find_all("a")            # all links
soup.find(id="main")          # by id
soup.find_all(class_="item")  # by class

# Extract link URLs
for link in soup.find_all("a"):
    print(link.get("href"))

# CSS selectors
soup.select("div.content p")      # CSS selector
soup.select_one("#main h2").text
```

---

### 28. SQLAlchemy — Database ORM

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, Session

engine = create_engine("sqlite:///app.db")

class Base(DeclarativeBase): pass

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)

Base.metadata.create_all(engine)

# CRUD
with Session(engine) as session:
    # Create
    session.add(User(name="Alice", age=30))
    session.commit()

    # Read
    users = session.query(User).filter(User.age > 20).all()
    user = session.get(User, 1)

    # Update
    user.age = 31; session.commit()

    # Delete
    session.delete(user); session.commit()
```

---

### 29. pytest — Testing

```python
# test_math.py
import pytest

def add(a, b): return a + b

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_add_strings():
    assert add("a", "b") == "ab"

# Test for exceptions
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        1 / 0

# Fixtures — reusable setup
@pytest.fixture
def sample_data():
    return {"name": "Alice", "score": 95}

def test_score(sample_data):
    assert sample_data["score"] > 90

# Parametrize — test multiple inputs
@pytest.mark.parametrize("a,b,result", [(1,2,3),(4,5,9)])
def test_add_param(a, b, result):
    assert add(a, b) == result

# Run: pytest test_math.py -v
```

---

### 30. pydantic — Data Validation

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List

class User(BaseModel):
    name: str
    age: int
    email: str
    tags: List[str] = []
    bio: Optional[str] = None

# Auto-validates on creation
user = User(name="Alice", age=30, email="a@b.com")
user.name           # "Alice"
user.model_dump()   # dict
user.model_dump_json()  # JSON string

# Validation error
User(name="Bob", age="not_a_number", email="x")  # raises ValidationError

# Custom validator
@validator("age")
def age_must_be_positive(cls, v):
    if v < 0: raise ValueError("Age must be positive")
    return v
```

---

## PART 4 — Confidence & Best Practices

### 31. Common Mistakes & How to Avoid Them

```python
# ❌ Mutable default argument
def add_item(item, lst=[]):  # BAD — lst shared across calls!
    lst.append(item); return lst

# ✅ Use None instead
def add_item(item, lst=None):
    if lst is None: lst = []
    lst.append(item); return lst

# ❌ Using == to check None
if x == None: ...  # BAD

# ✅ Use is
if x is None: ...  # GOOD

# ❌ Modifying list while iterating
for item in lst:
    if item < 0: lst.remove(item)  # BUG!

# ✅ Iterate a copy
for item in lst[:]:
    if item < 0: lst.remove(item)

# ❌ Catching all exceptions silently
try: ...
except: pass  # hides bugs!

# ✅ Catch specific exception
except ValueError as e: print(e)

# ❌ Not closing files
f = open("file.txt"); data = f.read()  # leak!

# ✅ Always use with
with open("file.txt") as f: data = f.read()
```

---

### 32. Reading Tracebacks

**When Python throws an error, read the traceback from BOTTOM to TOP:**

```
Traceback (most recent call last):
  File "app.py", line 10, in main     ← where it was called from
    result = divide(10, 0)
  File "app.py", line 5, in divide    ← where error actually happened
    return a / b
ZeroDivisionError: division by zero   ← ERROR TYPE: MESSAGE (read this first!)
```

| Error Type | Common Cause |
|---|---|
| `SyntaxError` | Typo, missing colon, mismatched brackets |
| `NameError` | Variable used before being defined |
| `TypeError` | Wrong type passed (e.g., int + str) |
| `ValueError` | Right type but wrong value (`int("abc")`) |
| `IndexError` | List index out of range |
| `KeyError` | Dict key does not exist |
| `AttributeError` | Object has no such method/attribute |
| `ImportError` | Module not found or not installed |
| `IndentationError` | Inconsistent or wrong indentation |

---

### 33. Debugging Guide

```python
# 1. Print debugging — quick and simple
print(f"DEBUG: x = {x}, type = {type(x)}")

# 2. breakpoint() — built-in interactive debugger (Python 3.7+)
def my_function(x):
    breakpoint()  # execution pauses here
    return x * 2

# In pdb: n=next, s=step, c=continue, p x=print x, q=quit

# 3. assert — sanity checks during development
assert len(data) > 0, "Data cannot be empty!"

# 4. logging instead of print (for production)
import logging
logging.debug(f"Value: {x}")

# 5. Pretty print complex objects
from pprint import pprint
pprint(my_dict)
```

> 💡 When stuck: (1) Read the error message, (2) Add print statements, (3) Google the exact error + your library name.

---

### 34. Problem Solving Approach

1. **Understand the problem** — what is the input? what is the expected output?
2. **Break it down** — split into smaller sub-problems
3. **Write pseudo-code first** — think in plain English before writing Python
4. **Start simple** — make it work first, then optimize
5. **Test with edge cases** — empty input, None, negative numbers, large data
6. **Refactor** — clean up once it works

> ⚠️ Never try to write the perfect solution on the first try. Get it working, then get it right.

---

### 35. When to Use Which Data Structure

| Use This | When You Need |
|---|---|
| `list []` | Ordered collection, duplicates allowed, indexed access |
| `tuple ()` | Immutable sequence, function return values, dict keys |
| `dict {}` | Key-value lookup, fast access by key, mapping |
| `set {}` | Unique values, fast membership check, set operations |
| `collections.deque` | Fast insert/pop from BOTH ends (queue, stack) |
| `collections.Counter` | Count occurrences of elements quickly |
| `collections.defaultdict` | Dict where missing keys get a default value |
| `numpy array` | Numerical data, math operations, performance-critical |
| `pandas DataFrame` | Tabular/CSV data, analysis, grouping, filtering |

---

### 36. Common Coding Patterns

```python
# Counting occurrences
from collections import Counter
counts = Counter(["a","b","a","c","b","a"])

# Grouping by key
from collections import defaultdict
groups = defaultdict(list)
for item in data:
    groups[item["category"]].append(item)

# Flattening a nested list
flat = [x for sublist in nested for x in sublist]

# Finding duplicates
dupes = [x for x in lst if lst.count(x) > 1]

# Frequency of each element
{x: lst.count(x) for x in set(lst)}

# Running total
import itertools
list(itertools.accumulate([1,2,3,4]))  # [1,3,6,10]

# Zip two lists into a dict
keys = ["a","b","c"]; vals = [1,2,3]
dict(zip(keys, vals))  # {"a":1,"b":2,"c":3}
```

---

### 37. Sorting Tricks

```python
# Basic sort
lst.sort()           # in-place
sorted(lst)          # new list

# Reverse sort
sorted(lst, reverse=True)

# Sort by key
people = [{"name":"Bob","age":30},{"name":"Alice","age":25}]
sorted(people, key=lambda x: x["age"])

# Sort strings case-insensitive
sorted(["Banana","apple","Cherry"], key=str.lower)

# Sort by multiple keys
sorted(people, key=lambda x: (x["age"], x["name"]))

# Sort tuples by second element
pairs = [(1,"b"),(3,"a"),(2,"c")]
sorted(pairs, key=lambda x: x[1])  # by letter

# Fastest: use attrgetter/itemgetter
from operator import itemgetter
sorted(people, key=itemgetter("age"))
```

---

### 38. Working with Nested Data

```python
# Nested dict access (safe)
data = {"user": {"profile": {"city": "Delhi"}}}
data.get("user", {}).get("profile", {}).get("city", "Unknown")

# Or use a helper
def deep_get(d, *keys, default=None):
    for k in keys:
        d = d.get(k, {}) if isinstance(d, dict) else default
    return d if d != {} else default

# Flatten nested list
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list): result.extend(flatten(item))
        else: result.append(item)
    return result

# List of dicts — get all values for a key
users = [{"name":"Alice"},{"name":"Bob"}]
names = [u["name"] for u in users]  # ["Alice","Bob"]

# Group list of dicts by a key
from itertools import groupby
from operator import itemgetter
for dept, members in groupby(sorted(users, key=itemgetter("dept")), key=itemgetter("dept")):
    print(dept, list(members))
```

---

### 39. Powerful Python One-Liners

| One-Liner | What It Does |
|---|---|
| `[x**2 for x in range(10)]` | Squares 0–9 |
| `list(map(int, ["1","2","3"]))` | Convert list of strings to ints |
| `{k:v for k,v in d.items() if v}` | Filter falsy values from dict |
| `max(lst, key=lambda x: x["score"])` | Dict with highest score |
| `sum(1 for x in lst if x > 0)` | Count positives |
| `", ".join(map(str, [1,2,3]))` | `"1, 2, 3"` |
| `dict(zip(keys, values))` | Two lists → dict |
| `[*set(lst)]` | Remove duplicates (order may vary) |
| `a, *b, c = [1,2,3,4,5]` | Unpack: a=1, b=[2,3,4], c=5 |
| `print(*lst, sep="\n")` | Print each item on a new line |
| `all(x > 0 for x in lst)` | True if all positive |
| `next((x for x in lst if x>5), None)` | First item > 5 or None |

---

### 40. PEP8 & Clean Code

| Rule | Example |
|---|---|
| `snake_case` for variables/functions | `my_variable`, `get_user_data()` |
| `PascalCase` for classes | `class UserProfile:` |
| `UPPER_SNAKE` for constants | `MAX_RETRIES = 3` |
| 4 spaces indentation | (never tabs) |
| Max 79 chars per line | Break long lines with backslash or parens |
| 2 blank lines between top-level | Between class/function definitions |
| 1 blank line inside class | Between methods |
| Docstrings for all public functions | `"""One-line or multi-line description."""` |
| Spaces around operators | `x = 1 + 2` (not `x=1+2`) |
| No spaces inside brackets | `f(x, y)` not `f( x, y )` |
| Imports at top, grouped | stdlib → third-party → local |

> 💡 Run `"pip install flake8 black"` — flake8 checks style, black auto-formats your code.

---

### 41. Async & Concurrency — Demystified

```python
# asyncio — single thread, non-blocking I/O
import asyncio

async def fetch_data(url):
    await asyncio.sleep(1)  # simulates I/O wait
    return f"Data from {url}"

async def main():
    # Run concurrently
    results = await asyncio.gather(
        fetch_data("url1"),
        fetch_data("url2"),
    )
    print(results)

asyncio.run(main())

# threading — for I/O-bound tasks
import threading

def task(name):
    print(f"Running {name}")

t = threading.Thread(target=task, args=("my_task",))
t.start()
t.join()  # wait for thread to finish
```

> 💡 Use asyncio for web requests, database calls. Use threading for parallel I/O. Use multiprocessing for CPU-heavy tasks.

---

## PART 5 — Coding Templates

*Copy-paste these templates as starting points. Fill in the blanks!*

---

### 42. Python Script Template

```python
#!/usr/bin/env python3
"""
Description: What this script does.
Usage: python script.py --input file.txt --verbose
"""

import argparse
import logging
import sys

logging.basicConfig(level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

def parse_args():
    parser = argparse.ArgumentParser(description="Script description")
    parser.add_argument("--input", required=True, help="Input file")
    parser.add_argument("--output", default="output.txt")
    parser.add_argument("--verbose", action="store_true")
    return parser.parse_args()

def main(args):
    logger.info(f"Starting with input: {args.input}")
    # Your logic here
    logger.info("Done!")

if __name__ == "__main__":
    args = parse_args()
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    try:
        main(args)
    except Exception as e:
        logger.error(f"Failed: {e}")
        sys.exit(1)
```

---

### 43. CLI App Template

```python
"""cli_app.py — Multi-command CLI tool"""
import argparse

def cmd_create(args):
    print(f"Creating: {args.name}")

def cmd_delete(args):
    print(f"Deleting: {args.name}")

def cmd_list(args):
    print("Listing all items...")

def main():
    parser = argparse.ArgumentParser(prog="mytool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_create = subparsers.add_parser("create", help="Create item")
    p_create.add_argument("name")
    p_create.set_defaults(func=cmd_create)

    p_delete = subparsers.add_parser("delete", help="Delete item")
    p_delete.add_argument("name")
    p_delete.set_defaults(func=cmd_delete)

    p_list = subparsers.add_parser("list", help="List items")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()

# Usage: python cli_app.py create myitem
#        python cli_app.py list
```

---

### 44. REST API Template (FastAPI)

```python
# pip install fastapi uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="My API", version="1.0")

class Item(BaseModel):
    id: Optional[int] = None
    name: str
    price: float

items_db = []

@app.get("/items", response_model=List[Item])
def get_items():
    return items_db

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id: return item
    raise HTTPException(status_code=404, detail="Not found")

@app.post("/items", status_code=201)
def create_item(item: Item):
    item.id = len(items_db) + 1
    items_db.append(item)
    return item

# Run: uvicorn main:app --reload
# Docs: http://localhost:8000/docs
```

---

### 45. Web Scraper Template

```python
# pip install requests beautifulsoup4
import requests
from bs4 import BeautifulSoup
import time, csv

HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_page(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        r.raise_for_status()
        return BeautifulSoup(r.text, "html.parser")
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None

def parse_items(soup):
    items = []
    for el in soup.select(".item"):  # adjust selector
        items.append({
            "title": el.select_one("h2").text.strip(),
            "link": el.select_one("a")["href"],
        })
    return items

def save_to_csv(data, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    all_items = []
    for page in range(1, 6):
        soup = scrape_page(f"https://site.com/page/{page}")
        if soup: all_items.extend(parse_items(soup))
        time.sleep(1)  # be polite, dont hammer the server!
    save_to_csv(all_items, "output.csv")
```

---

### 46. Data Analysis Template

```python
# pip install pandas matplotlib seaborn
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD
df = pd.read_csv("data.csv")

# 2. INSPECT
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())  # count nulls per column

# 3. CLEAN
df = df.dropna(subset=["important_col"])
df["col"] = df["col"].fillna(df["col"].median())
df = df.drop_duplicates()
df["date"] = pd.to_datetime(df["date"])

# 4. TRANSFORM
df["new_col"] = df["price"] * df["quantity"]
df = df.rename(columns={"old": "new"})

# 5. ANALYZE
print(df.groupby("category")["revenue"].sum())
print(df.corr())

# 6. VISUALIZE
fig, axes = plt.subplots(1, 2, figsize=(12,5))
df["revenue"].hist(ax=axes[0])
sns.boxplot(x="category", y="revenue", data=df, ax=axes[1])
plt.tight_layout()
plt.savefig("analysis.png")

# 7. EXPORT
df.to_csv("cleaned_data.csv", index=False)
```

---

### 47. OOP Project Template

```python
from abc import ABC, abstractmethod

class BaseEntity(ABC):
    """Abstract base class for all entities."""

    @abstractmethod
    def validate(self): ...

    @abstractmethod
    def to_dict(self): ...

class Product(BaseEntity):
    def __init__(self, name: str, price: float, stock: int = 0):
        self.name = name
        self.price = price
        self.stock = stock
        self.validate()

    def validate(self):
        if self.price < 0: raise ValueError("Price cannot be negative")
        if not self.name: raise ValueError("Name is required")

    def to_dict(self):
        return {"name":self.name,"price":self.price,"stock":self.stock}

    def __str__(self): return f"Product({self.name}, Rs.{self.price})"
    def __repr__(self): return f"Product(name={self.name!r})"
    def __eq__(self, other): return self.name == other.name

class DigitalProduct(Product):
    def __init__(self, name, price, download_url):
        super().__init__(name, price)
        self.download_url = download_url

    def to_dict(self):
        d = super().to_dict()
        d["url"] = self.download_url
        return d
```

---

### 48. File Processing Template

```python
from pathlib import Path
import logging, json

logger = logging.getLogger(__name__)

def process_file(input_path: str, output_path: str):
    inp = Path(input_path)
    out = Path(output_path)

    if not inp.exists():
        raise FileNotFoundError(f"Input not found: {inp}")

    out.parent.mkdir(parents=True, exist_ok=True)
    results = []

    try:
        with open(inp, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, 1):
                line = line.strip()
                if not line: continue
                # ↓ Your processing logic here
                processed = line.upper()
                results.append(processed)

        with open(out, "w", encoding="utf-8") as f:
            f.write("\n".join(results))

        logger.info(f"Processed {len(results)} lines → {out}")

    except Exception as e:
        logger.error(f"Processing failed: {e}")
        raise

if __name__ == "__main__":
    process_file("input.txt", "output.txt")
```

---

### 49. Database CRUD Template (SQLAlchemy)

```python
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import DeclarativeBase, Session

DATABASE_URL = "sqlite:///myapp.db"
engine = create_engine(DATABASE_URL, echo=False)

class Base(DeclarativeBase): pass

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False, unique=True)
    price = Column(Float, nullable=False)

Base.metadata.create_all(engine)

def create_product(name, price):
    with Session(engine) as s:
        s.add(Product(name=name, price=price))
        s.commit()

def get_all_products():
    with Session(engine) as s:
        return s.query(Product).all()

def update_price(product_id, new_price):
    with Session(engine) as s:
        p = s.get(Product, product_id)
        if p: p.price = new_price; s.commit()

def delete_product(product_id):
    with Session(engine) as s:
        p = s.get(Product, product_id)
        if p: s.delete(p); s.commit()
```

---

### 50. Unit Test Template (pytest)

```python
# tests/test_product.py
import pytest
from myapp.product import Product

# ── Fixtures ──────────────────────────────────────────
@pytest.fixture
def valid_product():
    return Product("Laptop", 999.99, stock=10)

@pytest.fixture
def empty_db(tmp_path):
    # Use temp dir for test DB
    return str(tmp_path / "test.db")

# ── Happy path tests ──────────────────────────────────
def test_product_created(valid_product):
    assert valid_product.name == "Laptop"
    assert valid_product.price == 999.99

def test_to_dict(valid_product):
    d = valid_product.to_dict()
    assert d["name"] == "Laptop"
    assert "price" in d

# ── Edge cases ────────────────────────────────────────
def test_negative_price_raises():
    with pytest.raises(ValueError, match="negative"):
        Product("X", -1)

def test_empty_name_raises():
    with pytest.raises(ValueError):
        Product("", 10)

# ── Parametrized ──────────────────────────────────────
@pytest.mark.parametrize("name,price", [
    ("A", 1.0), ("B", 99.99), ("C", 0.01)
])
def test_valid_products(name, price):
    p = Product(name, price)
    assert p.name == name

# Run: pytest tests/ -v --tb=short
```

---

### 51. Async App Template

```python
# pip install httpx
import asyncio
import httpx
import logging

logger = logging.getLogger(__name__)

async def fetch(client: httpx.AsyncClient, url: str) -> dict:
    try:
        r = await client.get(url, timeout=10)
        r.raise_for_status()
        return {"url": url, "status": r.status_code, "data": r.json()}
    except Exception as e:
        logger.error(f"Failed {url}: {e}")
        return {"url": url, "error": str(e)}

async def fetch_all(urls: list[str]) -> list[dict]:
    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, url) for url in urls]
        return await asyncio.gather(*tasks)

async def main():
    urls = [
        "https://httpbin.org/get",
        "https://jsonplaceholder.typicode.com/todos/1",
    ]
    results = await fetch_all(urls)
    for r in results:
        print(r["url"], "→", r.get("status", r.get("error")))

if __name__ == "__main__":
    asyncio.run(main())
```

---

### 52. ML Pipeline Template (scikit-learn)

```python
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# 1. LOAD
df = pd.read_csv("dataset.csv")
X = df.drop("target", axis=1)
y = df["target"]

# 2. ENCODE (if categorical target)
le = LabelEncoder()
y = le.fit_transform(y)

# 3. SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# 4. PIPELINE (scale + model in one)
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42))
])

# 5. TRAIN
pipe.fit(X_train, y_train)

# 6. EVALUATE
y_pred = pipe.predict(X_test)
print(classification_report(y_test, y_pred))

# 7. CROSS-VALIDATE
scores = cross_val_score(pipe, X, y, cv=5)
print(f"CV Accuracy: {scores.mean():.3f} ± {scores.std():.3f}")

# 8. SAVE MODEL
joblib.dump(pipe, "model.pkl")

# 9. LOAD & PREDICT
loaded = joblib.load("model.pkl")
loaded.predict(X_test[:5])
```

---

### 53. Config & Environment Template

```python
# pip install python-dotenv pydantic-settings
# .env file:
# DATABASE_URL=postgresql://user:pass@localhost/mydb
# SECRET_KEY=supersecretkey123
# DEBUG=true
# MAX_CONNECTIONS=10

from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    database_url: str = Field(..., env="DATABASE_URL")
    secret_key: str = Field(..., env="SECRET_KEY")
    debug: bool = Field(False, env="DEBUG")
    max_connections: int = Field(5, env="MAX_CONNECTIONS")
    app_name: str = "MyApp"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# Singleton pattern — load once, reuse everywhere
settings = Settings()

# Usage
print(settings.database_url)
print(settings.debug)

# In other modules
from config import settings
if settings.debug:
    print("Debug mode active")
```