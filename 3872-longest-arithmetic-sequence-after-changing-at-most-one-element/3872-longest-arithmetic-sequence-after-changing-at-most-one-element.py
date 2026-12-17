
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        # Step 1: Calculate adjacent differences
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        m = len(diff)

        # Step 2: Build left array
        left = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Step 3: Build right array
        right = [1] * m

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        # Step 4: Consider changing an endpoint
        ans = max(3, max(left) + 2)

        # Step 5: Consider changing a middle element
        for k in range(1, n - 1):

            L = left[k - 2] if k >= 2 else 0
            R = right[k + 1] if k + 1 < m else 0

            gap = nums[k + 1] - nums[k - 1]

            # Extend using the left side
            if L:
                d = diff[k - 2]

                if gap == 2 * d:
                    ans = max(ans, L + 3)

            # Extend using the right side
            if R:
                d = diff[k + 1]

                if gap == 2 * d:
                    ans = max(ans, R + 3)

            # Extend using both sides
            if L and R and diff[k - 2] == diff[k + 1]:
                d = diff[k - 2]

                if gap == 2 * d:
                    ans = max(ans, L + R + 3)

        return min(ans, n)
