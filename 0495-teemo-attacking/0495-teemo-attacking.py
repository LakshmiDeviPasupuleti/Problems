class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total=0
        for i in range(len(timeSeries)-1):
            dif=timeSeries[i+1]-timeSeries[i]
            total+=min(dif,duration)
        return total+duration