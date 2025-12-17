"""
i/p:apple
o/p:ape 
i/p:1231
o/p:123

"""


num=input()
lis=[]
for i in num:
    if i not in lis:
        lis.append(i)
print("".join(lis))