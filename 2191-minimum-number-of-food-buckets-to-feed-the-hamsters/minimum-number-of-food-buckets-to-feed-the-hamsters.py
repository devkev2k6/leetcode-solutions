class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in hamsters or hamsters[:2] in 'HH' or hamsters[-2:] in 'HH':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')