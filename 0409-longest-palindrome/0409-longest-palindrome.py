from collections import Counter

class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = 0

        for value in Counter(s).values():
            count += (value // 2) * 2

        return count + (count < len(s))