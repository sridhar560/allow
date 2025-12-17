n1=int(input())
n2=int(input())
print(n1)
print(n2)
for i in range(2,10):
    n3=n1+n2
    print(n3)
    n1=n2
    n2=n3

"""fib series is an sequence of number each number sum of other numbers
n1 ad n2 is getting number from the user input.
print the n1 and n2 numbers
for i in range(2,10)
setting the loop from starting index of 2 to 10.generally ending index reduced by 1.
n3=n1+n2
add n1 and n2 value and stored it in n3.
swaping n1 and n2,n3 value
n2 value stored in n1.now n1 having n2 value.
n3 value stored in n2.now n2 having n3 value.