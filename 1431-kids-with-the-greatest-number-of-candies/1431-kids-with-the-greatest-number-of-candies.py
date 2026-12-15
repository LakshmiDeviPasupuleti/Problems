class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_cand=max(candies)
        ans=[]
        for cand in candies:
            res=cand+extraCandies
            if res >= max_cand:
                ans.append(True)
            else:
                ans.append(False)
        return ans 