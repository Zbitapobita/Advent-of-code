from collections import Counter

with open("plik1.txt","r") as file:
    nums = file.read()

nums = [int(x) for x in nums.split()]

counts = Counter(nums)


top_three = counts.most_common()[:3]


most_common_one = top_three[0][0]
most_common_two = top_three[1][0]
most_common_three = top_three[2][0]

multiply_most = most_common_one*most_common_two*most_common_three
print(multiply_most)

least_three = counts.most_common()[-3:]
least_common_one = least_three[0][0]
least_common_two = least_three[1][0]
least_common_three = least_three[2][0]
multiply_least = least_common_one*least_common_two*least_common_three
print(multiply_least)

# Quicselect

def partition(arr, low, high):
    pivot = arr[high]
    i= low 
    pivot = arr[high]
    for j in range(low, high):
        if pivot[1]>=arr[j][1]:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i


def quickselect(arr, low, high, k):
    if low <= high:
        pivot_index = partition(arr, low, high)
        if pivot_index == k:
            return arr[pivot_index]
        elif pivot_index>k:
            return quickselect(arr, low, pivot_index-1, k)
        else:return quickselect(arr, pivot_index+1,high, k)
    return None

items = list(counts.items())
n = len(items)

least_common1 = quickselect(items, 0, n-1, 2)[0]
least_common2 = quickselect(items, 0, n-1, 1)[0]
least_common3 = quickselect(items, 0, n-1, 0)[0]
multiply_least_quickselect = least_common1*least_common2*least_common3
print(multiply_least_quickselect)

most_common1 = quickselect(items, 0, n-1, n-1)[0]
most_common2 = quickselect(items, 0, n-1, n-2)[0]
most_common3 = quickselect(items, 0, n-1, n-3)[0]
multiply_most_quickselect = most_common1*most_common2*most_common3
print(multiply_most_quickselect)
