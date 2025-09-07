def longestword(s):
    largeword = ""
    count = 0 
    curw =""
    for i, c  in enumerate(s):
        if c == ' ':
            if len(curw)>len(largeword):
                largeword = curw
            curw = ""
            count = 0
        elif c!=' ' and ( i== len(s) - 1):
            curw+=c
            if count>len(largeword):
                largeword = curw
        else:
            curw += c
            count+=1
    return largeword
    
res=longestword('this isasdfd long workd production')
print (res)
            