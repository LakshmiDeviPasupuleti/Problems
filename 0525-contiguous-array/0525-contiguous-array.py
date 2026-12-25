class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        maximum=0
        count=0
        seen={0:-1}
        for i in range(len(nums)):
                if nums[i]==0:
                    count -=1
                else:
                    count +=1
                if count in seen :
                    maximum=max(maximum,i-seen[count])
                else:
                    seen[count]=i
        return maximum