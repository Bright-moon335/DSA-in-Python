class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        if len(p) > len(s):
            return []

        p_count = [0] * 26
        s_count = [0] * 26

        for ch in p:
            p_count[ord(ch) - ord('a')] += 1

        result = []

        for i in range(len(p)):
            s_count[ord(s[i]) - ord('a')] += 1

        if s_count == p_count:
            result.append(0)

        for right in range(len(p), len(s)):

            left = right - len(p)

            s_count[ord(s[left]) - ord('a')] -= 1

            s_count[ord(s[right]) - ord('a')] += 1

            if s_count == p_count:
                result.append(left + 1)

        return result


solution = Solution()
s = 'cbaebabacd'
p = 'abc'
print(solution.findAnagrams(s,p))