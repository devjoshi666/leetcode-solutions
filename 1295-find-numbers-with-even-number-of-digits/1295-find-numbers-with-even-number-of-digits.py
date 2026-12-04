class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for i in range(len(nums)):
            temp=nums[i]
            digits=0
            while temp>0:
                temp=temp//10
                digits += 1
            if digits % 2 == 0:
                count += 1
        return count


            

        