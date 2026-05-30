Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#bitwise
a=3
b=4
a&b
0
a=5
b=5
a&b
5
a=9
b=4
a&b
0
bin(3)
'0b11'
bin(4)
'0b100'
bin(5)
'0b101'
bin(9)
'0b1001'
a=7
b=9
a|b
15
a=5
~a
-6
a=6
b=5
a~b
SyntaxError: invalid syntax
~ab
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    ~ab
NameError: name 'ab' is not defined. Did you mean: 'a'?
~b
-6
0b=9
SyntaxError: invalid binary literal
a=3
b=9
a^b
10
a=3
a<<2
12
a=3
a=5
a>>3
0
a>>1
2
a>>2
1
#string methods
#len()
a="krishna"
len(a)
7
a=""
len(a)
0
a=" "
len(a)
1
a="hello world "
len(a)
12
#count
a="twinkle twinkle little star"
a.count('twinkle')
2
a.count(' ')
3
a.count('l')
4
count(a)
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
#find a string
a="python"
a.find('t')
2
a.find('n')
5
a.find('p')
0
a=('hello hello')
a.find('l')
2
a.find('i')
-1

#escape sequences
#\n->new line
#\t->tab space
a='name\n mailid\t\n phone no'
print(a)
name
 mailid	
 phone no
a='name\nmailid\t\nphone no'
a='name=priya\nmailid=bnl@99\n\tmobileno=1111'
print(a)
name=priya
mailid=bnl@99
	mobileno=1111
#replace
	
a='hello this is bunny'
a.replace('hello','hy')
'hy this is bunny'
a.replace('hel','h')
'hlo this is bunny'
b='wait wait until you succeed'
b.replace('wait','work')
'work work until you succeed'
b.replace('wait','work',1)
'work wait until you succeed'
#upper
a='priya'
a.upper()
'PRIYA'
a.lower()
'priya'
a.capitalize()
'Priya'
a='hello evryone this is rupesh'
a.title()
'Hello Evryone This Is Rupesh'
a.capitalize()
'Hello evryone this is rupesh'
a.upper()
'HELLO EVRYONE THIS IS RUPESH'
a.lower()a.lower()
SyntaxError: invalid syntax
a.lower()
'hello evryone this is rupesh'
a='priya'
b='pooja'
a.title()b.title()
SyntaxError: invalid syntax
#true or false
a='hello'
a.isupper()
False
a.islower()
True
a.isalpha()
True
a.isdigit()
False
a=1234
a.isdigit
Traceback (most recent call last):
  File "<pyshell#96>", line 1, in <module>
    a.isdigit
AttributeError: 'int' object has no attribute 'isdigit'
a="1111"
a.digit()
Traceback (most recent call last):
  File "<pyshell#98>", line 1, in <module>
    a.digit()
AttributeError: 'str' object has no attribute 'digit'. Did you mean: 'isdigit'?
a.isdigit()
True
a.isnotdigit()
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    a.isnotdigit()
AttributeError: 'str' object has no attribute 'isnotdigit'. Did you mean: 'isdigit'?
a='pooja123'
a.isalnum()
True
a='pooja@123'
a.isalnum()
False
a='ppoja'
a.startswith('a)
             
SyntaxError: unterminated string literal (detected at line 1)
a='ppoja'a.startswith('a)
                      
SyntaxError: unterminated string literal (detected at line 1)
a='pooja'
                      
a.startswith('a')
                      
False
a.startswith('p')
                      
True
a.endswith('a)
           
SyntaxError: unterminated string literal (detected at line 1)
a.endswith('a')
...            
True
>>> a.endswith('i')
...            
False
>>> #strip()
...            
>>> #lstrip,#rstrip
...            
>>> a'      pooja             '
...            
SyntaxError: invalid syntax
>>> a='     pooja     '
...            
>>> a.strip()
...            
'pooja'
>>> a.lstrip()
...            
'pooja     '
>>> a.rstrip()
...            
'     pooja'
>>> a='     pooja is a student     '
...            
>>> a.strip()
...            
'pooja is a student'
>>> a.lstrip()
...            
'pooja is a student     '
>>> a.rstrip()
...            
'     pooja is a student'
>>> #split()
...            
>>> a='rupesh gopi kiran'
...            
>>> a.split()
...            
['rupesh', 'gopi', 'kiran']
>>> a='helloworld'
...            
>>> a.split()
...            
['helloworld']
