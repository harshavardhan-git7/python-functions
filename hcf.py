def hcf(n1,n2):
    if n1 > n2:
        ans=n2
    else:
        ans=n1
    for x in range(1,n1*n2+1):
        if n1 % x == 0 and n2 % x ==0:
            return x
print(hcf(5,6))