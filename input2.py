"""i/p:hello
o/p:idmkp

h->i(+1)
e->d(-1)
l->m(+1)
l->k(-1)
o->p(+1)"""

num=input()
call=[]
for i in range(len(num)):

#0,1,2,3,4
    ch=num[i]

    if ch.isalpha():
        if i%2==0:
            call.append (chr(((ord(ch)-97+1)%26)+97))
        else:
            call.append (chr(((ord(ch)-97-1)%26)+97))
    else:
        call.append(ch)
print("".join(call))

