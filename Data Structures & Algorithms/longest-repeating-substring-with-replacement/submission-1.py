class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left ,right = 0 , 0
        maxLen = 0

        charHash = [0] * 26

        for right in range(len(s)) :
            charHash[ord(s[right]) - ord('A')] += 1
            maxFreq = max(charHash)

            while (right - left + 1) - maxFreq > k :
                charHash[ord(s[left]) - ord('A')] -= 1
                left += 1

            maxLen = max(maxLen , right - left + 1)

        return maxLen

