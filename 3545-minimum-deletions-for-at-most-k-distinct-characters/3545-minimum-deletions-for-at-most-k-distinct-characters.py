class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26

        for c in s:
            freq[ord(c) - ord("a")] += 1
        
        freq.sort()

        return sum(freq[:26-k])