class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        left = 0
        right = m

        while left <= right:
            mid1 = (left + right) // 2
            mid2 = (m + n + 1) // 2 - mid1

            max1 = float('-inf') if mid1 == 0 else nums1[mid1 - 1]
            min1 = float('inf') if mid1 == m else nums1[mid1]

            max2 = float('-inf') if mid2 == 0 else nums2[mid2 - 1]
            min2 = float('inf') if mid2 == n else nums2[mid2]

            if max1 <= min2 and max2 <= min1:
                if (m + n) % 2 == 1:
                    return max(max1, max2)
                else:
                    return (max(max1, max2) + min(min1, min2)) / 2

            elif max1 > min2:
                right = mid1 - 1
            else:
                left = mid1 + 1