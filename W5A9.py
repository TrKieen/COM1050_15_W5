def sum_chu_so(x):
    s=0
    while x>0:
        s=s+x%10
        x=x//10
    return s

n = int(input())
print(sum_chu_so(n))

