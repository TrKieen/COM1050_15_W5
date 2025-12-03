def perfect(x):
    s=1
    for i in range(2,int(x/2)+1):
        if x%i==0:
            s=s+i
    if s==x:
        return True
    else:
        return False

a = int(input())
if perfect(a):
    print('Yes')
else:
    print('No')