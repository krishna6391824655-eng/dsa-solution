n1 = 8
n2 = 12
a, b = n1, n2
while b != 0:
    a, b = b, a % b

print((n1 * n2) // a)


        

