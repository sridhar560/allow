num=int(input(""))
res=1

while(num!=0):
    res=res*num
    num=num-1

print("the number is factorial:",res)

"""A factorial is nothing but the product of all positive numbers from 1 to n
example:
5!=5*4*3*2*1
while(num !=0)
this while loop it check the condition the given number is not equal to zero or not.if number is not equal to zero.then it will enter the loop
res=1
res=res*num
num=num-1
in that num value multiply with res and stored it res.each loop num value reduced by 1
5*4*3*2*1 =120.the final value stored in res.
"""