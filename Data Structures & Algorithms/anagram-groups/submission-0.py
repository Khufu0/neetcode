class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        bblocks: defaultdict[str, deque] = defaultdict(deque)
        res = []
        for i, s in enumerate(strs):
            encoded = self.encode_str(s)
            bblocks[encoded].append(i)
        for bb in bblocks:
            res.append([strs[i] for i in bblocks[bb]])
        return res

    
    def encode_str(self, s):
        res = ""
        freq = defaultdict(int)
        for ch in s:
          freq[ch] += 1
        for ch in sorted(freq):
          res += f"{ch}{freq[ch]}"
        return res

