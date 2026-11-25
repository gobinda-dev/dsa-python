class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        temp = []
        freq = {x: 0 for x in arr2}

        for num in arr1:
            if num in freq:
                freq[num] += 1
            else:
                temp.append(num)
        temp.sort()
        index = 0
        for elem, count in freq.items():
            for j in range(count):
                arr1[index] = elem
                index += 1
        for elem in temp:
            arr1[index] = elem
            index += 1
        return arr1


# frequency Bounded approach
class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        freq = [0] * 1001
        result = []
        for num in arr1:
            freq[num] += 1

        for num in arr2:
            result.extend([num] * freq[num])
            freq[num] = 0
        for i in range(1001):
            if freq[i] > 0:
                result.extend([i] * freq[i])
        return result
