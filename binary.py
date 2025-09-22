def binary(n,place):
    res=0
    while n > 0:
        rem = n % 2
        res += rem * place
        place *= 10
        n//=2
    return res
print(binary(14,1))