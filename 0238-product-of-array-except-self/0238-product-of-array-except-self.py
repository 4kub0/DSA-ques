class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        #using prefixing and suffixing,we'll init suffix and prefix as 1 and res array as 1*(len of nums)we'll traverse num left to right, multiplying current prefix into res[i] and updating prefix with nums[i]. then we'll traverse right to left doing the same, resultant res array would be the required array
        prefix=suffix=1
        l=len(nums)
        res=[1]*l
        for i in range(l):
            res[i]*=prefix
            prefix*=nums[i]
        for i in range(l-1,-1,-1):
            res[i]*=suffix
            suffix*=nums[i]
        return res    

            