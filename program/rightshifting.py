#right shifting by 3 positions
arr=[5,10,15,20,25,30,35]
pos=3
l=len(arr)
for i in range (l-1,pos-1,-1):
    arr[i]=arr[i-pos]
for i in range(0,pos):
    arr[i]=0
print(arr)