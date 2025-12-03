def vitri(x,k):
    for i in range(len(x)):
        if x[i]==k:
            return i+1
    return -1

x = list(map(int,input().split()))
k = int(input())
print(vitri(x,k))



