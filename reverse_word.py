num=input()
reverse=""
for i in range(len(num)-1,-1,-1):
    reverse=reverse+num[i]
print(reverse)

"""
for i in range(len(num)-1,-1,-1)
i range(0,1,2,3,4)
hello->0,1,2,3,4
-1 start index:4
-1 ending index:0
-1 decrement by 1

| i | num[i] | reverse |
| - | ------- | ------- |
| 4 | o       | "o"     |
| 3 | l       | "ol"    |
| 2 | l       | "oll"   |
| 1 | e       | "olle"  |
| 0 | h       | "olleh" |

"""

#palindrome without using inbuilt function
num=input()
reverse=""
temp=num
for i in range(len(temp)-1,-1,-1):
    reverse=reverse+temp[i]
    
if (num==reverse):
    print("the number is palindrome",num)

else:
    print("the number is not palindrome",num)