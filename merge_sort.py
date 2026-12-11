
def merge_sort(stops, steps=None):
    # create a list to record the sorting steps
    if steps is None:
        steps = []

    # a list with zero or one stop is already sorted
    if len(stops) <= 1:
        return stops.copy()

    # divide the list into two halves
    middle = len(stops) // 2

    left_half = stops[:middle]
    right_half = stops[middle:]

    # record the dividing step
    steps.append({
        "stops": stops.copy(),
        "colors": ["steelblue"] * len(left_half)
                  + ["mediumpurple"] * len(right_half),
        "description": "Divide the list into two smaller halves."
    })

    # recursively sort both halves
    left = merge_sort(left_half, steps)
    right = merge_sort(right_half, steps)

    # merge the two sorted halves
    return merge(left, right, steps)


def merge(left, right, steps):
    result = []
    i = 0
    j = 0

    # compare the crowd counts
    while i < len(left) and j < len(right):

        current = result + left[i:] + right[j:]

        colors = (
            ["seagreen"] * len(result)
            + ["steelblue"] * (len(left) - i)
            + ["mediumpurple"] * (len(right) - j)
        )

        # highlight the two stops being compared
        colors[len(result)] = "orange"
        colors[len(result) + len(left) - i] = "orange"

        # select the stop with the higher crowd count
        if left[i][1] >= right[j][1]:
            selected = left[i]
        else:
            selected = right[j]

        # record the comparison
        steps.append({
            "stops": current,
            "colors": colors,
            "description": (
                f"Compare {left[i][0]} ({left[i][1]}) "
                f"and {right[j][0]} ({right[j][1]}). "
                f"Select {selected[0]} next."
            )
        })

        # add the selected stop to the result
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # add any remaining stops
    result.extend(left[i:])
    result.extend(right[j:])

    # record the completed merge
    steps.append({
        "stops": result.copy(),
        "colors": ["seagreen"] * len(result),
        "description": (
            "Merge the stops in descending crowd count order."
        )
    })

    return result


if __name__ == "__main__":
    stops = [
        ("Library", 25),
        ("Student Centre", 12),
        ("Residence", 40),
        ("Main Campus", 18),
        ("Sports Centre", 32)
    ]

    steps = []
    ranked_stops = merge_sort(stops, steps)

    # display the final ranking
    for rank, (name, count) in enumerate(ranked_stops, 1):
        print(f"{rank}. {name}: {count} people")

    # display the number of recorded steps
    print(f"\nSorting steps recorded: {len(steps)}")
