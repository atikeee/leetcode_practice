class Solution(object):
    def permutationh(self,nums,curnums,level):
        if level == 0:
            return []
        if level ==1:
            res = []
            for n in nums:
                res.append([n])
            return res
        curres = self.permutationh(nums,curnums,level-1)
        res = []
        for cr in curres:
            for n in nums:
                if n not in cr:
                    res.append(cr+[n])
        print(res)
        return res


    
    def permutation(self, nums ):
        if not nums:
            return []
        curnums = list()
        return self.permutationh(nums,curnums,len(nums)) 

        

                

sol = Solution()
nums = [1,2,3]
res = sol.permutation(nums)
print(res)