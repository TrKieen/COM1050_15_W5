def dang_cau(s1,s2):
    if len(s1)!=len(s2):
        return False
    maps1=[0]*256
    maps2=[0]*256
    for i in range(len(s1)):
        char1 = ord(s1[i])
        char2 = ord(s2[i])
        if maps1[char1] != maps2[char2]:
            return False
        
        maps1[char1] = i+1
        maps2[char2] = i+1
        
    return True

a = input()
b = input()
kq = dang_cau(a,b)
if kq:
    print('True')
else:
    print('False')