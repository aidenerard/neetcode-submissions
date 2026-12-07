"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        pairs = []
        for pair in intervals:
            pairs.append((pair.start, pair.end))
        
        pairs.sort()
        minHeap = []
        for start, end, in pairs:
            if minHeap and start >= minHeap[0]:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, end)
        return len(minHeap)