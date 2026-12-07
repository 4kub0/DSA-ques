class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        #we just need to return the length of the longest sequence of consecutive elements from an unsorted array. So we'll create a set on the array, then iterate through the set, if num-1 is not in set(the number is the first in a sequence) then we'll calculate the length of the sequence by checking is num+length belongs to the set or not, and then updating the longest length seen so far. at the end we return that length
        numset=set(nums)
        longest=0
        for n in numset:
            if n-1 not in numset:
                length=1
                while n+length in numset:
                    length+=1
                longest=max(longest,length)
        return longest            