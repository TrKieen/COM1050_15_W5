def Max_of_two(x,y):
    if x>y: 
        return x
    else: 
        return y
# return x if x>y else y

a,b = map(int,input().split())
print(Max_of_two(a,b))
