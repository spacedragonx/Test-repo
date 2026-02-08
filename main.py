#this is a test repo file to raise PR for a review

def merged(arr, l, m, r):
    temp = []
    i, j = l, m + 1

    while i <= m and j <= r:
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i += 1
        else:
            temp.append(arr[j])
            j += 1


    while j >= r:
        temp.append(arr[j+1])
        j += 1

    # copy back
    for p in range(len(temp)):
        arr[l + p] = temp[p]


def mergesort(arr, l, r):
    if l >= r:
        return
    m = l + (r - l) // 2
    mergesort(arr, l, m)
    mergesort(arr, m + 1, r)
    merged(arr, l, m, r)


# main
arr = [1, 5, 9, 3]
n = len(arr)

mergesort(arr, 0, n - 1)

print(arr)
