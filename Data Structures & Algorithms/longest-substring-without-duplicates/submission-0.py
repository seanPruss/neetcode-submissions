class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        start = 0
        for end in range(len(s) + 1):
            current_substring = s[start:end]
            while len(current_substring) > len(set(current_substring)):
                start += 1
                current_substring = s[start:end]
            current_length = len(current_substring)
            max_length = max(current_length, max_length)
        return max_length