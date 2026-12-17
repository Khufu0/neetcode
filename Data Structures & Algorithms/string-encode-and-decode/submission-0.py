class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += f"{len(s)}|{s}"
        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        strs = []
        n = len(s)
        i = 0
        while i < n:
            l = s[i]
            i += 1
            while s[i].isdigit():
                l += s[i]
                i += 1
            i += 1
            l = int(l)
            strs.append(s[i : i + l])
            i += l
        return strs
