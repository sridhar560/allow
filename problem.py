"""check whether given numbers are even or odd
def fun(x):
    if(x%2==0):
        return "even"
    else:
        return "odd"
        
x=int(input())
result=fun(x)
print(result)"""

"""check whether given numbers prime or not
def fun(x):
    if (x<2):
        return "not prime"
    for i in range(2,int(x**0.5)+1):
        if(x%i==0):
            return "not prime"
    return "prime"

x=int(input())
result=fun(x)
print(result)"""



"""generator prime number between 1 to 100
def fun(x):
    if (x<2):
        return False
    for i in range(2,int(x**0.5)+1):
        if(x%i==0):
            return False
    return True

def generator(start,end):
    call=[]
    for i in range(start,end+1):
        if fun(i):
            call.append(i)
    return call

result=generator(1,100)
print(result)"""
"""given number to make factorial

x=int(input())
fact=1
while(x!=0):
    fact=fact*x
    x=x-1
print(fact)"""

"""fibanocci series
n1=0
n2=1
print(n1)
print(n2)
for i in range(0,10):
    n3=n1+n2
    print(n3)
    n1=n2
    n2=n3"""

"""check given numbers is armstrong or not
x=int(input())
temp=x
result=0
while(temp!=0):
    rem=temp%10
    result=result+(rem**3)
    temp=temp//10

if(result==x):
    print(x,"armstrong")
else:
    print(x,"not a armstrong")"""

"""can u make a number in reverse digit
x=int(input())
rev=0
while(x!=0):
    rem=x%10
    rev=rev*10+rem
    x=x//10

print(rev)"""
"""check whether given numbers are leap or not
year=int(input())
if (year%4==0 and (year%100!=0 or year%400==0)):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")"""

"""check whether given numbers are palindrome or not
x=int(input())
temp=x 
rev=0
while(temp!=0):
    rem=temp%10
    rev=rev*10+rem
    temp=temp//10

if(rev==x):
    print(x,"is a palindrome number")
else:
    print(x,"not a palindrome number")"""

"""i/p:1234 
o/p:5432

x=int(input())
res=0
while(x!=0):
    rem=x%10
    res=res*10+rem
    x=x//10

result=res+1111
print(result)
"""
"""i/p:hello
o/p:idmkp   
a b c d e f g h i j k l m n o p q r s t u v w x y z
h->i(+1)
e->d (-1)
l->m(+1)
l->k(-1)
o->p(+1)
x=input()
out=[]
for i in range(len(x)):
    ch=x[i]
    if ch.isalpha():
        if i%2==0:
            out.append (chr(((ord(ch)-97+1)%26)+97))
        else:
            out.append (chr(((ord(ch)-97-1)%26)+97))
    else:
        out.append(ch)

print("".join(out))"""

"""
i/p:hello
o/p:olleh

x=input()
result=x[::-1]
print(result)
"""

"""
i/p:hello
o/p:olh

x = input("Enter a string: ")
result = x[::-2]
print(result)"""

"""
i/p:hello
o/p:hell

x=input()
result=x[0:4]
print(result)"""

"""i/p:hello
o/p:e

x=input()
result=x[1:2]
print(result)"""

"""i/p:-6,-2,1,5
o/p:-6 -2

x=input()
num=x.split(",")
result=num[0:2]
print(result)
results=" ".join(result)
print(results)"""

"""i/p:1,3,6,7,8
o/p:1,3,7

x=input()
num=x.split(",")
result=num[0:5:2]
print(result)
"""
"""i/p:1,3,6,7,8
o/p:3,7

x = input()  # e.g., "1,3,6,7,9"
num = x.split(",")  # Split the input by commas
result = num[1::2]  # Start from index 1, and take every second element

print(','.join(result))  # Join the result with commas and print"""


"""input:programming
output:p:1,r:2,o:1,g:2,a:1,m:2,i:1,n:1

x=input()
result=[]
for char in x:
    if char not in result:
        count=x.count(char)
        result.append(char)
        print(f"{char}:{count}",end=",")
"""

"""input:education
output:dctn

x=input()
result=['a','e','i','o','u']
li=[]
for char in x:
    if char not in result:
        li.append(char)
print(''.join(li))"""

"""input:madam
output:palindrome or not palindrome

x=input()
temp=x
result=temp[::-1]
if result==x:
    print("palindrome")
else:
    print("not palindrome")
"""

"""Swap Case

Input: "PyThOn"

Output: "pYtHoN"

x=input()
print(x.swapcase())

"""
"""input:1,3,5,7,9
output:3,7

x = input("Enter comma-separated numbers: ")  # Example: 1,3,5,7,9
num = x.split(",")                            # ['1', '3', '5', '7', '9',"10"]
result = num[2::2]                            # ['3', '7']
print(",".join(result))                      # Output: 3,7

"""

"""input:[2,5,8,9]
output:[10]

x=input()
x=x.strip("[]")
num=x.split(",")
sum=0
for i in num:
    if int(i)%2==0:
        sum=sum+int(i)
print([sum])

"""
"""
x=eval(input())

sum=0
for i in x:
    if i%2==0:
        sum=sum+i
print([sum])


"""

"""input:[1,2,4,5,3,4,5,6,7]
output:[2,6,7]
# Input: Single list from the user
x = input("Enter the list (comma separated): ").split(",")  # Example: 1,2,2,3,4

# Convert the string inputs into integers
x = [int(i) for i in x]

# Find the elements that appear only once (unique elements)
unique_elements = [item for item in x if x.count(item) == 1]

# Output the result
print("Unique elements in the list:", unique_elements)


"""
"""i/p:[1,2,3,4][2,3,5]
o/p:[1,4,5]
# Input: Two lists from the user
list1 = input("Enter the first list (comma separated): ").split(",")  # Example: 1,2,3,4
list2 = input("Enter the second list (comma separated): ").split(",")  # Example: 2,3,5

# Convert the string inputs into integers
list1 = [int(x) for x in list1]
list2 = [int(x) for x in list2]

# Convert the lists to sets
set1 = set(list1)
set2 = set(list2)

# Find the symmetric difference (elements that are unique to each list)
unique_elements = list(set1 & set2)

# Output the result
print("Unique elements from both lists:", unique_elements)"""
"""
i/p:['p','y,'t','h','o','n']
o/p:["python"]
# Input: List of characters
char_list = input("Enter a list of characters (comma separated): ").split(",")  # Example: p,y,t,h,o,n

# Convert the list of characters into a string
result = ''.join(char_list)

# Output the result
print("Resulting string:", result)"""


"""input:[2,3,6,3,8]
o/p:max:6,min:2
x=eval(input())

print("max:",max(x))
print("min:",min(x))
"""
"""
Count Occurrences of an Element

Input: List: [1,2,2,3,3,3,3,2,4]

Output: 2,2,2,3,3,3
x = input("Enter the list (comma separated): ").split(",")  # Example: 1,2,2,3,4

# Convert the string inputs into integers
x = [int(i) for i in x]

# Find the elements that appear only once (unique elements)
unique_elements = [item for item in x if x.count(item) != 1]

# Output the result
print("Unique elements in the list:", unique_elements)


x=input()
p=input()
num=x.split(",")
count=num.count(p)
print("count:",count)

x=input().split(",")
temp=x
res=temp[::-1]
if res==x:
    print("yes")
else:
    print("no")"""

"""Count Vowels in a String

Input: "education"

Output: 5

x=input()
result=['a','e','i','o','u']
count=0
for i in x:
    if i in result:
        count=count+1
print(count)"""

"""
Reverse Each Word in a Sentence

Input: "hello world"

Output: "olleh dlrow"
x=input()
num=x.split(" ")
result=[nums[::-1] for nums in num]

print(" ".join(result))"""


"""
Remove All Special Characters

Input: "he@llo!#wor^ld"

Output: "helloworld"

import re

text = input("Enter text: ")  # e.g., he@llo!#wor^ld
cleaned = re.sub(r'[^a-zA-Z0-9]', '', text)  # Remove everything except letters and numbers
print("Output:", cleaned)
"""
