class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashSet = set()
        left , right , longest = 0 , 0 , 0

        for char in s :
            while char in hashSet :
                hashSet.remove(s[left])
                left += 1

            longest = max(longest , (right - left + 1))
            hashSet.add(s[right])
            right += 1


        return longest