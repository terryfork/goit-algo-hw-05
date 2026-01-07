def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    best_diff = -1
    best_mid = -1
    i = 0

    while low <= high:
        i+=1 
        mid = (high + low) // 2

        # якщо x більше за значення посередині списку, ігноруємо ліву половину
        if arr[mid] < x:
            low = mid + 1
 
        # якщо x менше за значення посередині списку, ігноруємо праву половину
        elif arr[mid] > x:
            diff = arr[mid]-x
            if diff < best_diff or best_diff == -1:
                best_diff = diff
                best_mid = mid
            high = mid - 1
 
        # інакше x присутній на позиції і повертаємо його
        else:
            return (i, mid)
 
    return (i, best_mid)

arr = [2.11, 3.22, 4.33, 10.44, 40.55]
x = 10
iterations, result = binary_search(arr, x)
if result != -1:
    print(f"Nearest element {arr[result]} has been found at index {result} for {iterations} iterations")
else:
    print(f"Suitable element hasn't been found in array for {iterations} iterations")
    