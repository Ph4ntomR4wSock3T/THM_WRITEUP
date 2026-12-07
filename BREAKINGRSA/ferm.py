#!/usr/bin/python3
# gmpy2 is a C-coded Python extension module that supports
# multiple-precision arithmetic.
# pip install gmpy2
from math import isqrt
from math import lcm

def factorize(n):
    # since even nos. are always divisible by 2, one of the factors will
    # always be 2
    if (n & 1) == 0:
        return (n/2, 2)

    # isqrt returns the integer square root of n
    a = isqrt(n)

    # if n is a perfect square the factors will be ( sqrt(n), sqrt(n) )
    if a * a == n:
        return a, a

    while True:
        a = a + 1
        bsq = a * a - n
        b = isqrt(bsq)
        if b * b == bsq:
            break

    return a + b, a - b

with open("id_rsa_hex","r") as f:
	data = f.read().replace(":","").replace("\n","").replace(" ","")
number = int(data,16)

print(number)

p,q=factorize(number)
#vous pouvez afficher pour voir p et q
#print(f"p ={p}   q={q}")

diffpq = abs(p-q)

print(f"\n diff numerical {diffpq}")
