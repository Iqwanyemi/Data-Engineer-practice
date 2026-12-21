1. To find the second largest value in the list:
lst = [10, 20, 30, 50, 50]

second_highest = sorted(set(lst))[-2]

print(second_highest)
** output: 30
==============================
2. To reverse a list using 2 pointer approach:

def reverse(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]

        left += 1
        right -= 1

    return arr


arr1 = [3, 4, 5, 6, 7, 8]

print(reverse(arr1))
========================
3.Find the longest word in a given string.

- Input: ""I am going to office""
- Output: ""office""

a = "I am going to office"

words = a.split()

longest = max(words, key=len)

print(longest) # office
====================================
4.a=[1,1,2,2,3,4,5,5]

first non-repeated value in the list 

for i in a:
  if a.count(i)==1:
    print(i)
    break
 ===(or)====

from collections import Counter

freq = Counter(a)
res = next((i for i in a if freq[i]==1),None)
print(res) #3
====================================
5.d1 = {"a":10,"b":16}
d2 = {"a":5,"c":20}
from collections import Counter
d3 = Counter(d1) + Counter(d2)

print(dict(d3))
===============================
6.a = {"a", "b", "c", "d"}
b = {"a", "b", "c", "d", "e", "f"}

result = sorted(list(a) + list(b))

print(result) # ['a', 'a', 'b', 'b', 'c', 'c', 'd', 'd', 'e', 'f']
------(or)--------------
from collections import Counter

a = {"a", "b", "c", "d"}
b = {"a", "b", "c", "d", "e", "f"}

c = Counter(a) + Counter(b)

result = sorted(c.elements())

print(result)
=================================
7.to connect rest api using Py
import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url, timeout=30)

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print("Error:", response.status_code)

    ====================================
8.  to take the index of the highest value - skip 1st row and if next 2 values are same value skip that value 
lst = [3, 5, 5, 7, 8, 9]
for i in range(1, len(lst) - 1):
      if lst[i] == lst[i + 1]:
        print(i + 2)
        break
    =======================================
    9. check the string is anagram - using 2 pointer approach:
a = 'madami'

left = 0
right = len(a)-1

while left < right:
    if a[left] != a[right]:
        print("False")
        break
    left +=1
    right -=1
else:
    print("True")
===================
10.shallow copy and deep copy:
import copy

a=[[1,2],[3,4]]
b=copy.copy(a)
b[0][0]=100
print(a)
print(b)
**output:
[[100, 2], [3, 4]]
[[100, 2], [3, 4]]
-----------------------
a=[[1,2],[3,4]]
b=copy.deepcopy(a)
b[0][0]=100
print(a)
print(b)
**output:
[[1, 2], [3, 4]]
[[100, 2], [3, 4]]
