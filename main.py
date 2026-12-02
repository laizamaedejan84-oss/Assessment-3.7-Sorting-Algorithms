def create_unsorted_array(full_name: str) -> list[str]:
    unsorted_array = []
    for ch in full_name.upper():
        # Exclude symbols and spaces (only alphabetic letters allowed)
        # Discard duplicate letters
        if ch.isalpha() and ch not in unsorted_array:
            unsorted_array.append(ch)
    return unsorted_array


def bubble_sort(unsorted_array: list[str]) -> list[str]:
    sorted_array = unsorted_array.copy()
    n = len(sorted_array)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]
                swapped = True
        if not swapped:
            break

    return sorted_array


def main():
    full_name = "LAIZA MAE DEJAN"

    unsorted_array = create_unsorted_array(full_name)
    sorted_array = bubble_sort(unsorted_array)

    print("Full Name:", full_name)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:", sorted_array)


if __name__ == "__main__":
    main()