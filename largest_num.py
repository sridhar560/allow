#second largest number
num=list(map(int,input("enter the number").split()))
#example:1 2 3 4 5
#input().split()-->['1','2','3','4','5']
#map-->[1,2,3,4,5]
first=second=float('-inf')
#in that first and second variable stored negative infinite value ,if any number in list takes bigger
for i in num:
#num value stored in i
    if i>first:
#if i is greater than first,shift variable first,second variable
        second=first
        first=i
    elif i > second and i !=first:
        second=i
print("second largest number",second)


"""
example
first=-inf
second=-inf
[1,2,3,4,5]

iteration:1
(1>-inf)
first=1
second=-inf

iteration:2
(2>1)
first=2
second=1

iteration:3
(3>2)
first=3
second=2

iteration:4
(4>3)
first:4
second:3

iteration:5
(5>4)
first:5
second:4
------------------------------------------
example[1,3,2,4,5]
iteration1
first=-inf
second=-inf
(1>-inf)
first=1
second=-inf

iteration2
(3>1)
first=3
second=1

iteration 3
(2>3)false
(2>1)and (2!=1)true
second=2

iteration 4
(4>3)
first:4
second:3

iteration 5
(5>4)
first:5
second:4
"""