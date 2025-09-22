def lcm(n1,n2):
    if n1 > n2:
        ans = n1
    else:
        ans = n2
    for val in range(1,n1*n2+1):
        if val % n1 == 0 and val % n2 ==0:
            return val
       
        
print(lcm(2,4))
        
             