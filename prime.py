
num=int(input(""))

if num <=1:
    print("not a prime number",num)

else:
    for i in range(2,num):
        if num%i==0:
            print("not a prime number",num)
            break
    else:
        print("number is prime number",num)



"""explanation:
prime number is nothing but the number is divisble by 1 or divisble itself

num=int(input())
i am getting the number from user

if num <=1:
in that generally 0 and 1 not a prime number so that i mention if user enter 0 and 1 it output comes not a prime number

else:
    for i in range(2,num):
i setting the range for loop(start index is 2 and end index is num).generally num should reduced by 1 digit.

        if num%i==0:
            print("not prime")
            break
    else:
        print("prime number")

if example user enter:2
range(2,2)
this will exit the loop because ending index reduced by 1 and no number to check here.
exit the loop print the else statement.

other example 7
range(2,3,4,5,6)
if (7%2%3%4%5%6==0):
    if any number is divisible by num so it called as not a prime number and not divisble it break the statement and print the else statement
"""