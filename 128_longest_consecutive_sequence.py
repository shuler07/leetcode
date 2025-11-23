from collections import defaultdict

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        need = []
        been = defaultdict(list)
        processed = set()
        for num in nums:
            if num in been:
                numbeen = been[num]
                if len(numbeen) == 1:
                    borders = need[numbeen[0]]
                    if num == borders[0]:
                        borders[0] = num - 1
                        been[num - 1].append(numbeen[0])
                    else:
                        borders[1] = num + 1
                        been[num + 1].append(numbeen[0])
                else:
                    indTo, indFrom = min(numbeen), max(numbeen)
                    if need[indTo][0] == num:
                        need[indTo][0] = need[indFrom][0]
                        been[need[indFrom][0]].remove(indFrom)
                        been[need[indFrom][0]].append(indTo)
                    else:
                        need[indTo][1] = need[indFrom][1]
                        been[need[indFrom][1]].remove(indFrom)
                        been[need[indFrom][1]].append(indTo)
                    need[indFrom] = [0, 0]
                been.pop(num)
            elif num not in processed:
                need.append([num - 1, num + 1])
                been[num - 1].append(len(need) - 1)
                been[num + 1].append(len(need) - 1)
            # print(num, need, been, end='\n\n')
            processed.add(num)
        
        if len(nums) == 0: return 0
        return max([j - i - 1 for i, j in need])