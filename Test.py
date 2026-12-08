#Question-6
def binary_search(arr,target,start=0,end=None):
    end=len(arr)-1 if end is None else end
    if start>end:
        return False
    while start<=end:
        mid=(start+end)//2
        if arr[mid]>=target:
            return True
        else:
            if arr[mid]<target:
                return binary_search(arr,target,start,end=mid-1)
            else:
                return binary_search(arr,target,start=mid+1,end=end)
arr=[]
n=int(input("Enter the length of the list:"))
for i in range(n):
    num=int(input("Enter the elements of the list:"))
    arr.append(num)
target=int(input("Enter the target number:"))
if binary_search(arr,target):
    print(f"{target} is present in the list")
else:
    print(f"{target} is not present in the list")

