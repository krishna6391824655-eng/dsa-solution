n = 370
temp = n
total = 0 
while n>0:
    dig = n % 10
    total = total + dig **3
    n = n //10

if total == temp :
    print ("Armstrong")
else:
    print("Not Armstrong")


# Armstrong means sab ka cube total to number