class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lst_counter = Counter(nums)
        freq_buckets = [[] for _ in range(len(nums) + 1)]
        for num,freq in lst_counter.items():
            freq_buckets[freq].append(num)
        result = []
        for i in range(len(freq_buckets) - 1, 0, -1): # go backwards
            for num in freq_buckets[i]:
                result.append(num)
                # Once we have k elements, we can stop and return
                if len(result) == k:
                    return result