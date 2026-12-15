class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)

        for i in range(n-m+1):
            if haystack[i:i + m] == needle:
                return i
        return -1

solution = Solution()
haystack = "sadbutsad"
needle = "sad"
print(solution.strStr(haystack,needle))