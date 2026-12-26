class Solution:
    def maxProduct(self, s: str) -> int:
        palindromes = {}
        n = len(s)
        for mask in range(1, 1 << n):
            subseq = [s[i] for i in range(n) if (mask & (1 << i))]
            if subseq == subseq[::-1]:
                palindromes[mask] = len(subseq)
        
        max_product = 0
        for m1, len1 in palindromes.items():
            for m2, len2 in palindromes.items():
                if not (m1 & m2):
                    if len1 * len2 > max_product:
                        max_product = len1 * len2
        return max_product