# Take input from user
num = list(map(int, input("Enter the numbers: ").split()))

# Initialize smallest and second smallest to positive infinity
smallest = second_smallest = float('inf')

# Loop through each number in the list
for i in num:
    if i < smallest:
        second_smallest = smallest
        smallest = i
    elif i < second_smallest and i != smallest:
        second_smallest = i
print("Second smallest number:", second_smallest)

"""
[1,2,3,4,5]
smallest=inf
second_sma=inf
iteration1
(1<2)
smallest=1
second_sma=inf

iteration2
(2<1) false
(2<inf and 2!=1)