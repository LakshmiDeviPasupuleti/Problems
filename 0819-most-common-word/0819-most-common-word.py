class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        words=re.findall(r'[a-z]+', paragraph.lower())
        res={}
        for word in words:
            if word not in banned:
                res[word] = res.get(word, 0) + 1

        return max(res, key=res.get)