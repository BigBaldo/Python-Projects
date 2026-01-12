def quick_sort(arr):

    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[0]

    less = []
    equal = []
    more = []

    for element in arr:
        if element < pivot:
            less.append(element)

        elif element == pivot:
            equal.append(element)

        elif element > pivot:
            more.append(element)

    sorted_less = quick_sort(less)
    sorted_more = quick_sort(more)

    return sorted_less + equal + sorted_more
