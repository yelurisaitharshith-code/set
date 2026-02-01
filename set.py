Python 3.6.7 (v3.6.7:6ec5cf24b7, Oct 20 2018, 13:35:33) [MSC v.1900 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #sets
>>> #sets{}
>>> a={2,3,4.4,"python",5+8j,True,False}
>>> print(a)
{False, True, 2, 3, 4.4, 'python', (5+8j)}
>>> type(a)
<class 'set'>
>>> #issubset()
>>> a={1,2,3,4,5,6}
>>> b={4,5,6,7,8}
>>> a.issubset(b)
False
>>> a.issubset(a)
True
>>> #union
>>> a={1,2,3,4,5,5,5}
>>> b={6,7,8,9,1,2}
>>> a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> #intersection()
>>> a={2,3,4,5,6}
>>> b={2,4,5,6}
>>> a.intersection()
{2, 3, 4, 5, 6}
>>> #difference()
>>> a={2,3,4,5,6,7,}
>>> b={2,3,4,5,6,55}
>>> a.dfference()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.dfference()
AttributeError: 'set' object has no attribute 'dfference'
>>> a.dfference(a)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a.dfference(a)
AttributeError: 'set' object has no attribute 'dfference'
>>> a.dfference(b)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.dfference(b)
AttributeError: 'set' object has no attribute 'dfference'
>>> a.difference(b)
{7}
>>> #update()
>>> a={2,4,6,8}
>>> b={1,3,5}
>>> a.update(b)
>>> 
>>> a
{1, 2, 3, 4, 5, 6, 8}
>>> b.update(a)
>>> b
{1, 2, 3, 4, 5, 6, 8}
>>> #symmetric_difference()
>>> a={1,2,3,4,5}
>>> b={1,7,8,9,2}
>>> a.symmetric_difference(b)
{3, 4, 5, 7, 8, 9}
>>> b.symmetric_difference(a)
{3, 4, 5, 7, 8, 9}
>>> #difference_update()
>>> a={1,2,3,4,5,6,7,8}
>>> b={1,2,3,4,5}
>>> a.difference_update(b)
>>> 
>>> a
{6, 7, 8}
>>> b.difference_update(a)
>>> b
{1, 2, 3, 4, 5}
>>> #intersection_update()
>>> a{1,2,3,4,5}
SyntaxError: invalid syntax
>>> a={1,2,3,4,5}
>>> b={1,2,3}
>>> a.intersection_update(b)
>>> a
{1, 2, 3}
>>> b.intersection_update(a)
>>> b
{1, 2, 3}
>>> #symmetric_diffrence_update()
>>> a={2,3,4,5,6}
>>> b={1,2,3,4,5}
>>> #pop()
>>> a={1,2,3,4,5}
>>> b={1,7,8,9,0}
>>> a.pop()
1
>>> b.pop(0)
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    b.pop(0)
TypeError: pop() takes no arguments (1 given)
>>> #remove()
>>> b.remove(o)
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    b.remove(o)
NameError: name 'o' is not defined
>>> b={1,7,8,9,0}
>>> b.remove(0)
>>> b
{1, 7, 8, 9}
>>> #copy()
>>> a={1,2,3}
>>> a.copy()
{1, 2, 3}
>>> b=a.copy(a)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    b=a.copy(a)
TypeError: copy() takes no arguments (1 given)
>>> b
{1, 7, 8, 9}
>>> #clear()
>>> a={1,2,4}
>>> a.clear()
>>> a
set()
>>> #count
>>> #index
>>> #len
>>> #discart()
>>> a={1,2,3}
>>> a.discart(3)
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    a.discart(3)
AttributeError: 'set' object has no attribute 'discart'
>>> a
{1, 2, 3}
>>> a.discard(2)
>>> a
{1, 3}
>>> #disjoint()
>>> 
