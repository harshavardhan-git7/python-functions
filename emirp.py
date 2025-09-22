def reverse(n):
    rev=0
    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n//=10
    return rev
def prime(n):
    if n > 2:
        for x in range(2,n//2+1):
            return False
    return True
n=13
val=reverse(13)
if reverse(n) and prime(n) and val!=n:
    print('Emirp')
else:
    print('Not Emirp')