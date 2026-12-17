#left shifting by 3 positions
arr=[5,10,15,20,25,30,35]
pos=3
l=len(arr)
for i in range (0,l-pos):
    arr[i]=arr[pos+i]
for i in range(l-pos,l):
    arr[i]=0
print(arr)