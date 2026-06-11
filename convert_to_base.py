def to_base(n, base):
    if n == 0:
        return '0'
    digits = ""

    while n > 0:
        n, remainder = divmod(n, base)
        digits = str(remainder)+digits 
    return digits

print(to_base(9,3))
print(to_base(9,4))
print(to_base(9,5))
print(bin(9)[2:])