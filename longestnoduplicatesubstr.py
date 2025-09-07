def lengthOfLongestSubstring( s):
        substr = set()
        maxsz = 0 
        i = 0 # left sliding pointer
        for c in s:
            if c in substr:
                while 1:
                    print('remove' , s[i],c)
                    substr.remove(s[i])
                    i+=1
                    if s[i-1] == c: 
                        break
                substr.add(c)
            else:
                substr.add(c)
                if len(substr)>maxsz:
                    maxsz = len(substr)
        print("substr",substr)
        print ("len",maxsz)
s = "abcabde"
def canConstruct(pattern,s):
        
        t1={}
        t2={}
        curw=""
        i = 0
        s+=" "
        for c in s:
            if i >= len(pattern):
                return False
            if c!= ' ':
                curw+=c
            if curw and c==' ':
                print(i,curw,pattern)
                if pattern[i] in t1:
                    if t1[pattern[i]] != curw:
                        return False
                else:
                    t1[pattern[i]] = curw
                if curw in t2:
                    if t2[curw] != pattern[i]:
                        return False
                else:
                    t2[curw] = pattern[i]
                curw=""
                i+=1
        if i != len(pattern):
            return False
        return True
def wordBreak(s,wordDict):
    for w in wordDict:
        s=s.replace(w,'')
    print(s)
    if s:
        return False
    return True
s = "leetcode"
wordDict = ["leet","code"]


res=wordBreak(s,wordDict)
#p = "abb"
#s = "abb"
#res=canConstruct(p,s)
print (res)
       