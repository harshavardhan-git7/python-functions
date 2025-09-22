def disarum(n,pow,dup):
    total=0
    while n > 0:
        rem = n % 10
        total += rem ** pow
        pow -=1
        n//=10
    if total == dup:
        return 'Disarum Number'
    return 'Not a Disarum Number'
n=135
pow=len(str(n))
print(disarum(n,pow,n))