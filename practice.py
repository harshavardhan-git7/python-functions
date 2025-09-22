s=input().split()
res=[]
for i in s:
    count=0
    const=''
    for j in i:
        if j in 'a,e,i,o,u,A,E,I,O,U':
            count +=1
        else:
            const += j
    res.append((i,count,const))
print(res)