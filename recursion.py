def fact(x):
#5
    if(x==0 or x==1):
        return 1
#1
    return x*fact(x-1)

#5*(4)*(3)*2
#loop stop



num=int(input())
res=fact(num)
print("factorial number",res)