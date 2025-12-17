def fun(x):
    if x<=1:
        return False
    for i in range(2,x):
        if x%i==0:
            return False
    else:
        return True

def generator(start,end):
    call=[]
    for i in range(start,end+1):
        if fun(i):
            call.append(i)
    return call

ran=generator(1,100)
print(ran)

"""
def fun (x)
this function definiton named as fun(x) and one input paramter(x).this function check the number is prime or not prime number.
if x<=1:
    usally 0 and 1 is not a prime number so that if number is less than 0 and 1 are not prime number 
for i in range(2,x)
if x%i==0:

else
return true

basically setting range for loop 
example input 2
range(2,2)
generally ending index reduced by 1 .in that no number to check here (empty)

def generator(start,end)
this is other function named as generator and it having two parameter(start,end).it having roles to generator number from 1 to 100

call=[]
i am creating the list

for i in range (start,end+1)
i am setting the range (1,100)
if fun(i)
this as if statement in that calling the fun().in that if number is prime then it will append in list

ran=generator(1,100)
in that i am calling the generator function and mentioned two input parameted for this generator(1,100).the finall result stroed in ran variable .


