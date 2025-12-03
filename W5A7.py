def cal(x,y,operat):    
    if operat=='+':
        return x+y
    elif operat=='-':
        return x-y
    elif operat=='*':
        return x*y
    elif operat=='/':
        if y==0:
            return 'None'
        else:
            return round(x/y,2)

a,b = map(float,input().split())
ope = input()
print(cal(a,b,ope))