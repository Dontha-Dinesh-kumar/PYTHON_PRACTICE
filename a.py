Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> s=set(1,2)
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    s=set(1,2)
TypeError: set expected at most 1 argument, got 2
>>> s=set(1,2,)
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    s=set(1,2,)
TypeError: set expected at most 1 argument, got 2
>>> s=set(1,)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    s=set(1,)
TypeError: 'int' object is not iterable
>>> s=set("1",)
>>> s.add("5")
>>> s
{'1', '5'}
>>> s.discard("6",None)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    s.discard("6",None)
TypeError: set.discard() takes exactly one argument (2 given)
>>> s.discard("6")
>>> s
{'1', '5'}
>>> s.discard("1",None)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    s.discard("1",None)
TypeError: set.discard() takes exactly one argument (2 given)
>>> s.discard("1")
>>> s
{'5'}
>>> s.clear()
>>> s
set()

