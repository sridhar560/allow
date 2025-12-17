num=int(input(""))
temp=num
res=0
while(temp!=0):
    rem=temp%10
#%modules operator is used for spilt the number one by one from the last.it takes the remainder value
    res=res+(rem*rem*rem)
#this is formula for to find the armstrong number

    temp=temp//10
#omit the last value.it takes the quotient value

if(res==num):
    print("this is armstrong number",num)
else:
    print("this is not armstrong number:",num)








"""what is Armstrong?
A armstrong is nothing but sum of each digit to the power of number digit that equal to number itself.

(or) 

break the number into digits,cube them ,add them up.if we get same number back its an armstrong numbers.
153
1*3+5*3+3*3=153 this armstrong
"""