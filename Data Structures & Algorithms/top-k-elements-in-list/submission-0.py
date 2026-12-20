class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = defaultdict(int)
        arr2 = []

        for i in nums:
            arr[i] += 1

        while k != 0:
            #print("arr: ", arr)
            max_num = max(arr, key=arr.get)
            #print("max_num: ", max_num)
            arr2.append(max_num)
            #print("arr2: ", arr2)
            del arr[max_num]
            k -= 1

        return arr2

        

            
        




        
        

            
       