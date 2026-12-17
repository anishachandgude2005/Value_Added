#Delete the element at specific position and shift the elements
arr=[5,10,15,20,25,30]
pos=4

for i in range(pos,len(arr)-1):
    arr[i]=arr[i+1]

arr[len(arr)-1]=0
print(arr)