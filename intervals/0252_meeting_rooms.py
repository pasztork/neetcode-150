class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals: list[Interval]) -> bool:
        intervals = sorted(intervals, key=lambda i: i.start)
        for i in range(1, len(intervals)):
            if intervals[i - 1].end > intervals[i].start:
                return False
        return True


s = Solution()
assert not s.canAttendMeetings([Interval(0, 30), Interval(5, 10), Interval(15, 20)])
assert s.canAttendMeetings([Interval(5, 8), Interval(9, 15)])
