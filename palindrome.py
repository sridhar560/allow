num=int(input())
res=0
temp=num
while(temp!=0):
    rem=temp%10
#123
    res=res*10+rem
    temp=temp//10

if(res==num):
    print("the number is plaindrome",num)
else:
    print("the number is not plaindrome",num,res)









"""what is plaindrome?
A plaindrome is nothing but the number or word , phrase that will have same both direction(fordward,backward) """
