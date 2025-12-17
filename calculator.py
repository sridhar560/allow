

"""
num=int(input())
num2=int(input())
choice=input()
if choice=='+':
    print("value:",num+num2)
elif choice=='-':
    print("value:",num-num2)
elif choice=='*':
    print("value:",num*num2)
elif choice=='//':
    print("value:",num//num2)
"""
def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    if(y==0):
        print("this number is not divsible")
    return x//y
num=int(input())
num2=int(input())
choice=input()
if choice=='+':
    print("value:",add(num,num2))
elif choice=='-':
    print("value:",sub(num,num2))
elif choice=='*':
    print("value:",mul(num,num2))
elif choice=='//':
    print("value:",div(num,num2))