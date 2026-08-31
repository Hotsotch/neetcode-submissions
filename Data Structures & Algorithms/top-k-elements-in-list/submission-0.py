class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        output = []
        counter = Counter(nums)
        #print(counter.most_common)
        counting = 0 
        for element, count in counter.most_common():
            #print(counting, k, element)
            if counting < k:
                output.append(element)
            counting += 1
                
        return output
        