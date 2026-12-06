class Solution:
    def minWindow(self, s: str, t: str) -> str:

        from collections import Counter

        if len(t) > len(s):
            return ""

        need = Counter(t)
        window = {}

        have = 0
        required = len(need)

        left = 0

        res = [-1, -1]
        resLen = float("inf")

        for right in range(len(s)):

            ch = s[right]

            window[ch] = window.get(ch, 0) + 1

            if ch in need and window[ch] == need[ch]:
                have += 1

            while have == required:

                if (right - left + 1) < resLen:
                    res = [left, right]
                    resLen = right - left + 1

                leftChar = s[left]

                window[leftChar] -= 1

                if leftChar in need and window[leftChar] < need[leftChar]:
                    have -= 1

                left += 1

        if resLen == float("inf"):
            return ""

        return s[res[0]:res[1] + 1]
