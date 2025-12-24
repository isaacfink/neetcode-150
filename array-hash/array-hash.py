class Solution:
    """
    https://neetcode.io/problems/duplicate-integer/question?list=neetcode150
    O(n) time | O(n) space
    """

    def hasDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)

        return False

    """
    https://neetcode.io/problems/is-anagram/question?list=neetcode150
    O(n log n) time | O(1) space
    """

    def isAnagram(self, s: str, t: str) -> bool:
        return (
            True
            if "".join(sorted([x for x in s])) == "".join(sorted([x for x in t]))
            else False
        )

    """
    https://neetcode.io/problems/two-integer-sum/question?list=neetcode150
    O(n) time | O(n) space
    """

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_hash_map: dict[int, int] = {}

        for index, num in enumerate(nums):
            complement = target - num
            if complement in num_hash_map:
                return [num_hash_map[complement], index]
            num_hash_map[num] = index

        return []

    """
    https://neetcode.io/problems/anagram-groups/question?list=neetcode150
    O(n * m) time | O(n) space
    """

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hash_map: dict[str, list[str]] = {}
        for string in strs:
            sorted_string = "".join(sorted([x for x in string]))
            if sorted_string in hash_map:
                hash_map[sorted_string].append(string)
            else:
                hash_map[sorted_string] = [string]

        return [x for x in hash_map.values()]

    """
    https://neetcode.io/problems/top-k-elements-in-list/question?list=neetcode150
    O(n log n) time | O(n) space
    """

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hash_map: dict[int, int] = {}
        for num in nums:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1

        return sorted(hash_map.keys(), key=lambda x: hash_map[x], reverse=True)[:k]

    """
    https://neetcode.io/problems/string-encode-and-decode/question?list=neetcode150
    O(m + n) time | O(n) space
    """

    def encode(self, strs: list[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def decode(self, s: str) -> list[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            decoded.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return decoded

    """
    https://neetcode.io/problems/products-of-array-discluding-self/question?list=neetcode150
    O(n) time | O(n) space
    """

    def productExceptSelf(self, nums: list[int]) -> list[int]:
        products = []
        prefix_products = [1]
        suffix_products = [1]
        n = len(nums)

        for i in range(n):
            prefix_products.append(prefix_products[-1] * nums[i])
            suffix_products.append(suffix_products[-1] * nums[n - i - 1])

        for i in range(n):
            products.append(prefix_products[i] * suffix_products[n - i - 1])

        return products

    """
    https://neetcode.io/problems/valid-sudoku/question?list=neetcode150
    O(n ^ 2) time | O(n ^ 2) space
    """

    def isValidSudoku(self, board: list[list[str]]) -> bool:
        SIZE = 9
        for i in range(SIZE):
            square_seen = set()
            row_seen = set()
            col_seen = set()
            for j in range(SIZE):
                s_cell = board[(i // 3) * 3 + (j // 3)][(i % 3) * 3 + (j % 3)]
                r_cell = board[i][j]
                c_cell = board[j][i]

                if s_cell != "." and s_cell in square_seen:
                    print(f"returning false for square: {i}")
                    return False
                if r_cell != "." and r_cell in row_seen:
                    print(f"returning false for row: {i}")
                    return False
                if c_cell != "." and c_cell in col_seen:
                    print(f"returning false for col: {i}")
                    return False

                square_seen.add(s_cell)
                row_seen.add(r_cell)
                col_seen.add(c_cell)
        return True

    """
    https://neetcode.io/problems/longest-consecutive-sequence/question?list=neetcode150
    O(n ** 2) time | O(n) space
    """

    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums:
            cur_conseq = 1
            while num + 1 in nums_set:
                cur_conseq += 1
                num += 1
            longest = max(cur_conseq, longest)

        return longest


sol = Solution()
