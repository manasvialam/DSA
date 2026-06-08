class Solution:
    def longestSubarray(self, arr, k):
        sum_seen_index = {}  # prefix_sum -> first index
        res = 0
        pref_sum = 0

        for i in range(len(arr)):
            pref_sum += arr[i]

            # If subarray starts from index 0
            if pref_sum == k:
                res = i + 1

            # If (pref_sum - k) exists, then a subarray with sum k exists
            if (pref_sum - k) in sum_seen_index:
                res = max(res, i - sum_seen_index[pref_sum - k])

            # Store only first occurrence of prefix sum
            if pref_sum not in sum_seen_index:
                sum_seen_index[pref_sum] = i

        return res