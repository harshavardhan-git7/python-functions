def reverse(n):
    total = 0
    while n > 0:
        rem = n % 10
        total = total *10 + rem 
        n//=10
    return total
def prime(n):
    if n < 2:
        return False
    for x in range(2,n//2+1):
        if n % x ==0:
            return False
    return True
n=11
if reverse(n) and prime(n):
    print('polyprime')
else:
    print('Not Prime')
