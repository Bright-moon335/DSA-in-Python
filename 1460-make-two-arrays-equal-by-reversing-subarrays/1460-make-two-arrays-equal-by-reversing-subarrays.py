class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:
        count = {}

        for num in target:
            count[num] = count.get(num, 0) + 1

        for num in arr:
            if num not in count:
                return False
            count[num] -= 1

            if count[num] < 0:
                return False
        return True