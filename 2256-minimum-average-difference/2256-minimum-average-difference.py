class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        sum_first: int = 0
        sum_last: int = sum(nums)
        min_abs_diff = float('inf')
        answer = 0
        if len(nums) == 1:
            return 0
        for i in range(len(nums)):
            sum_first += nums[i]
            sum_last -= nums[i]

            if len(nums) -1-i == 0:
                abs_diff = int(sum_first / (i+1))
            else:
                abs_diff = abs(int(sum_first / (i+1)) - int(sum_last/(len(nums)-1-i)))
            
            if abs_diff < min_abs_diff:
                answer = i
                min_abs_diff = abs_diff
            # print(i, abs_diff, answer)
        return answer



        