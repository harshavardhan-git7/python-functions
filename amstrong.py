def amstrong(n,l,temp):
    total=0
    for x in range(1,n+1):
        rem=n % 10
        total += rem ** l
        n//=10
    if total == temp:
        return 'Amstrong'
    return 'Not Amstrong'
        
n=153
l=len(str(n))
print(amstrong(n,l,n))
