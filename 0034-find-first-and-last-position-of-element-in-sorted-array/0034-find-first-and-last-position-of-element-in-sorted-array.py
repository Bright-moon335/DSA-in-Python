class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def findFirst():
            low = 0
            high = len(nums) - 1
            ans = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    ans = mid
                    high = mid - 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return ans

        def findLast():
            low = 0
            high = len(nums) - 1
            ans = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    ans = mid
                    low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return ans

        first = findFirst()
        last = findLast()

        return [first, last]
solution = Solution()
nums = [5,7,7,8,8,10]
target = 6
print(solution.searchRange(nums,target))