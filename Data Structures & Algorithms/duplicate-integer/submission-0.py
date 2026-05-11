class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         found_nums = []
         for num in nums:
            if num in found_nums:
                return True
            found_nums.append(num)
         return False