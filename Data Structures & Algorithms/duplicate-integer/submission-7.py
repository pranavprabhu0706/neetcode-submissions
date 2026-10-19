class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupnums=set(nums)
        if len(dupnums)==len(nums):
            return False
        else:
            return True
