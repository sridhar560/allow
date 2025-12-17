num=int(input())
res=0
while(num!=0):
    rem=num%10
#123
    res=res*10+rem
    num=num//10

print("reverse the value",res)
