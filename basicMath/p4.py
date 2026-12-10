n =121
x = n
rev =0
while n > 0 :
     dig = n%10
     rev = rev *10 + dig
     n = n//10

if rev == x:
    print("True")
else:
    print("False")

