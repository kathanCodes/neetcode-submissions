class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # finding pivot 

        left, right = 0 , len(nums)- 1
        pivot = 0

        while left <= right :
            mid = (left + right)// 2

            if (nums[mid] == nums[-1] or nums[mid] < nums[mid + 1]) and (mid == 0 or nums[mid] < nums[mid-1]) :
                pivot = mid
                break

            if nums[mid] > nums[right] :
                left = mid + 1

            else :
                right = mid - 1

        
        left , right = 0, len(nums)-1

        if target <= nums[right] :
            left = pivot

        elif target > nums[right] :
            right = pivot - 1


        print(pivot,left , right)
        while left <= right :
            mid = (left + right)//2

            if nums[mid] == target :
                return mid 

            elif nums[mid] > target :
                right = mid - 1

            else :
                left = mid + 1

        return -1 

