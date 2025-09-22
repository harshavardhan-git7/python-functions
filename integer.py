def integer(n,pow=0):
    result = 0
    while n > 0:
        rem = n % 10
        result += rem *(2**pow)
        pow +=1
        n//=10
    return result
print(integer(1110))