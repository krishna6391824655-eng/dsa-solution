n = 25 
big = 0
while n > 0:
    dig = n%10
    if dig > big:
        big = dig
    n = n//10

      
print (big) 

