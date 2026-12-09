class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency ={}
        #count frequency
        for num in nums:
            frequency[num] =frequency.get(num,0)+1
        #sort by frequency
        sorted_items = sorted(frequency,key=frequency.get,reverse = True) 

       

        #RETURN TOP K ELEMENT
        return sorted_items[:k]
        