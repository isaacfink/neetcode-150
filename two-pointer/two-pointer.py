class Solution:
    """
    https://neetcode.io/problems/is-palindrome/history
    O(n) time | O(1) space
    """

    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        while i <= j:
            if not str.isalnum(s[i]):
                i += 1
                continue
            if not str.isalnum(s[j]):
                j -= 1
                continue
            if s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1

        return True

    """
    https://neetcode.io/problems/two-integer-sum-ii/question?list=neetcode150
    O(n ^ 2) time | O(1) space
    """

    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # This can also be solved with a nested iteration
        i, j = 0, 1
        while True:
            if numbers[i] + numbers[j] == target:
                break
            j += 1
            if j >= len(numbers):
                i += 1
                j = i + 1
        return [i + 1, j + 1]

    """
    https://neetcode.io/problems/three-integer-sum/question?list=neetcode150
    O(n ^ 2) time | o(n) space
    """

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        triplets = set()
        nums.sort()

        for i, num in enumerate(nums):
            lhs = i + 1
            rhs = len(nums) - 1

            while lhs < rhs:
                res = (num, nums[lhs], nums[rhs])
                total = sum(res)
                if total == 0:
                    triplets.add(res)
                    lhs += 1
                    rhs -= 1
                elif total < 0:
                    lhs += 1
                else:
                    rhs -= 1

        return list(triplets)

    """
    https://neetcode.io/problems/max-water-container/question?list=neetcode150
    O(n) time | O(1) space
    """

    def maxArea(self, heights: list[int]) -> int:
        area = 0
        l, r = 0, len(heights) - 1
        while l < r:
            area = max(area, min(heights[l], heights[r]) * (r - l))

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return area

    """
    https://neetcode.io/problems/trapping-rain-water/question?list=neetcode150
    O(n) time | O(n) space
    """

    def trap(self, height: list[int]) -> int:
        left, right = [0], [0]

        for i in range(len(height)):
            left.append(max(left[-1], height[i]))
            right.append(max(right[-1], height[len(height) - i - 1]))

        return sum(
            [
                max(0, min(left[i], right[len(right) - i - 1]) - x)
                for i, x in enumerate(height)
            ]
        )


sol = Solution()
