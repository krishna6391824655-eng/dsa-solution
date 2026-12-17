# from collections import Counter
arr =[1,2,2,3,3,3]
# count = 0
# freq = Counter(arr)
# for key , val in freq.items() :
#     if val > count :
#         count = val
#         num = key

# print(num)

freq = {}
minval =0 
max = 0
for i in arr :
    freq [i] = freq.get(i,0)+1


for key , val in freq.items():
    if val > minval or val == minval and key < max:
        minval = val
        max = key

print(max)
