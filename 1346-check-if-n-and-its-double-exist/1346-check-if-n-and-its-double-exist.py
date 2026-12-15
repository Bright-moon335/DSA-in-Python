class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        for i in range(len(arr)):
            double = 2 * arr[i]
            for j in range(len(arr)):
                if i!=j and arr[j] == double:
                    return True
        return False
solution = Solution()
arr = [10,2,5,3]
print(solution.checkIfExist(arr))
        