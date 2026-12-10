class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}
        for i, x in enumerate(nums):
            pos[x] = i
        for old, new in operations:
            pos[new] = pos.pop(old)
        for val, i in pos.items():
            nums[i] = val
        return nums