num=input()
vowel=['a','e','i','o','u']
count=0
for i in num:
    if i in vowel:
        count=count+1
print(count)