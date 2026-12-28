
class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        count = [0] * (1 << 10)

        count[0] = 1
        mask = 0
        ans = 0

        for ch in word:
            bit = ord(ch) - ord('a')

            # Toggle the current character's bit
            mask ^= (1 << bit)

            # Case 1: All characters have even frequency
            ans += count[mask]

            # Case 2: Exactly one character has odd frequency
            for i in range(10):
                new_mask = mask ^ (1 << i)
                ans += count[new_mask]

            # Store the current prefix mask
            count[mask] += 1

        return ans
