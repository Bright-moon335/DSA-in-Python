class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        count = 0
        previous = None
        for num in nums:
            if num != previous:
                count += 1
                previous = num
            if count == 3:
                return num
        return nums[0]