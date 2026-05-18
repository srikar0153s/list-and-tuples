Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list: A list should be in square brackets
a=["string in a list",34,True,34j+2,33.75,False]
print(a)
['string in a list', 34, True, (2+34j), 33.75, False]
type(a)
<class 'list'>
b=45.34
type(b)
<class 'float'>
b=[345.34]
type(b)
<class 'list'>
#append: we can only add one value to a list using append
a=["codegnan","python","hyd","vja"]
a.append("full stack")
a
['codegnan', 'python', 'hyd', 'vja', 'full stack']
 a.append("java")
 
SyntaxError: unexpected indent
a.append("java")
a
['codegnan', 'python', 'hyd', 'vja', 'full stack', 'java']
a=["list","tuple","set","dictionary"]
a.extend("python","java","c++","c")
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a.extend("python","java","c++","c")
TypeError: list.extend() takes exactly one argument (4 given)
a.extend(["python","java","c++","c"])
a
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c']
a.extend(["name","place"])
a
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
#index: It is used to show the position of a value in the list
a
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
a.index("java")
5
a.index("name")
8
a.index("python")
4
a.index("place")
9
#copy(): copy is used to copy the data in the list
a.copy()
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
b=a.copy()
b
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
c=b.copy()
c
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
#clear(): clear is used to delete all the data in the list
c
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
c.clear()
c
[]
b
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
b.clear()
b
[]
#sort: sort is used to sort the data in ascending order
a
['list', 'tuple', 'set', 'dictionary', 'python', 'java', 'c++', 'c', 'name', 'place']
a.sort()
a
['c', 'c++', 'dictionary', 'java', 'list', 'name', 'place', 'python', 'set', 'tuple']
b=[23,1,86,45,23,7.12]
b.sort()
b
[1, 7.12, 23, 23, 45, 86]
c=[34,"string",35+7j,True,False,34.45]
c.sort()
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    c.sort()
TypeError: '<' not supported between instances of 'str' and 'int'
#reverse(): reverse is used to arrange the data in descending order. It also reverse the list with different datatypes
a=["idle",34.45,True,23j,False,23]
a.reverse()
a
[23, False, 23j, True, 34.45, 'idle']
#pop(): pop is used to delete a value in a list. It can alse delete the data in in a particular position
a
[23, False, 23j, True, 34.45, 'idle']
a.pop()
'idle'
a
[23, False, 23j, True, 34.45]
a.pop(1)
False
a
[23, 23j, True, 34.45]
#remove:remove is used to delete the value in the list(pop is used to remove index position in the list)
a
[23, 23j, True, 34.45]
a.remove(23j)
a
[23, True, 34.45]
a.remove(True)
a
[23, 34.45]
a.remove()
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    a.remove()
TypeError: list.remove() takes exactly one argument (0 given)
a.remove(1)
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    a.remove(1)
ValueError: list.remove(x): x not in list
#count(): count is used to count the repeated values in the list
a=[22,63,33,1164,22,364]
a.count(22)
2
a.count(1)
0
a.count(33)
1
a.count(a)
0
a.count("a")
0
a=["pythoncode"]
a.count("o")
0
a.count(o)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    a.count(o)
NameError: name 'o' is not defined
len(a)
1
a="pythoncode"
len(a)
10
>>> #tuple: tuple is immutabale. Once data is entered we cannot add or change the data i tuple. Tuple is represented in brackets()
>>> a=(78,True,38j+3,"string data",False,32.5)
>>> print(a)
(78, True, (3+38j), 'string data', False, 32.5)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> index(False)
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    index(False)
NameError: name 'index' is not defined
>>> a.index(False)
4
>>> a.index("string data")
3
>>> a.index(0)
4
>>> a.index(True)
1
>>> a.index(78)
0
