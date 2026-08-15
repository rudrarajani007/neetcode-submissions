class Solution:
    def longestConsecutive(self, arr):
        n = len(arr)

        if n == 0:
            return 0

        arr.sort()

        count = 1
        ans = 1

        for i in range(n - 1):
            if arr[i] + 1 == arr[i + 1]:
                count += 1
                ans = max(ans, count)

            elif arr[i] == arr[i + 1]:
                continue

            else:
                count = 1

        return ans