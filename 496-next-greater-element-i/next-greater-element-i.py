
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        stack = []
        nge = {}

        # Find next greater element for nums2
        for num in nums2:

            while stack and stack[-1] < num:
                nge[stack.pop()] = num

            stack.append(num)

        # Remaining elements have no greater element
        for num in stack:
            nge[num] = -1

        # Build answer for nums1
        return [nge[num] for num in nums1]
