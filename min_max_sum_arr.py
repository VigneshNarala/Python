def min_max_sum(arr):
    total_sum = sum(arr)
    min_sum = total_sum - max(arr)
    max_sum = total_sum - min(arr)
    print(min_sum, max_sum)
arr = list(map(int, input().split()))
min_max_sum(arr)