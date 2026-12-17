#Insert a value at specific position by shifting 
arr=[5,10,15,20,25]
l=len(arr)-1
pos=2

for i in range(l,pos-1,-1):
    arr[i]=arr[i-1]
    

arr[pos]=0
print(arr)