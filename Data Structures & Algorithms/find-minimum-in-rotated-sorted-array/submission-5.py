class Solution:
    def findMin(self, nums: List[int]) -> int:
        left , right = 0 , len(nums)-1

        while left <= right :
            mid = (left + right)// 2

            if (nums[mid] == nums[-1] or nums[mid] < nums[mid + 1]) and (mid == 0 or nums[mid] < nums[mid-1]) :
                return nums[mid]

            if nums[mid] > nums[right] :
                left = mid + 1

            else :
                right = mid - 1


        return -1
