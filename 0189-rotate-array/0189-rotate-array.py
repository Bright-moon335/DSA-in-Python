class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n
        result = [0] * n
        for i in range(n):
            new_index = (i+k) % n
            result[new_index] = nums[i]
        nums[:] = result
solution = Solution()
nums = [1,2,3,4,5,6,7]
k = 3
print(solution.rotate(nums, k))
        