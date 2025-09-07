class Solution(object):
    def isAnagram(self, s, t):
        if (len(s)!=len(t)):
            return False
        h = {}
        for c in s:
            if c in h:
                h[c]+=1
            else:
                h[c]=1
        res = True
        #print('t',t)
        for c in t:
            #print(c)
            #print(h.get(c))
            if c in h.keys():
                print ('test')
                h[c]-=1
                if h[c]==0:
                    del h[c]
            else:
                res = False
                break
        #print (h)
        return False if h else res

                

sol = Solution()
s = 'abay'
t = 'yaba'
res = sol.isAnagram(s,t)
print(res)