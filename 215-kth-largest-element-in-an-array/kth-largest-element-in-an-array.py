from heapq import heapify, heappush,heappop
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        min_heap = nums[:k]
        heapify(min_heap)
        for num in nums[k:]:
            
            if min_heap[0] < num:
                heappop(min_heap)
                heappush(min_heap, num)
        
        return min_heap[0]
        