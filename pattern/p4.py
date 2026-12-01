
class pattern :
    def pt(self , n):
        for i in range(0,n):
            for j in range(0,i):
                print(i,end= " ")

            print()



obj = pattern()
obj.pt(n=5)


