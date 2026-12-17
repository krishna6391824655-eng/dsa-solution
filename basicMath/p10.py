# GCD = > do number ko completely divide krne vala sabse bada common divisor
n1 = 12
n2= 18 
gcd = 1 
for i in range(1 ,min(n1 , n2)+1):
    if n1%i==0 and n2%i == 0 :
        gcd = i

print(gcd)

# 12 = > 1 , 2, 3 ,4 ,6
# 18 => 1 , 2 , 3 , 6

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a