import sys
from collections import defaultdict


def calculateTotalJoltage(batteries):
    total = 0
    for battery in batteries:
        res = calculateJoltage(battery.strip(), 12)
        total += int(res)
        print("for battery: ", battery, res)
    return total


def calculateJoltage(battery, count):
    battery_length = len(battery)
    if battery_length <= count:
        return battery

    max_value = "0"
    max_count = 0
    max_indexes = []

    for index, cell in enumerate(battery):
        if cell > max_value:
            max_value = cell
            max_count = 1
            max_indexes = [index]
        elif cell == max_value:
            max_count += 1
            max_indexes.append(index)

    if max_count >= count:
        return max_value * count
    final = ""
    rem_len = count - max_count
    for i in range(max_count):
        index = max_indexes[-i - 1]
        if index == battery_length - 1:
            final = max_value + final

        else:
            if i == 0:
                sub_res = calculateJoltage(battery[max_indexes[-i - 1] + 1 :], rem_len)
            else:
                sub_res = calculateJoltage(
                    battery[max_indexes[-i - 1] + 1 : max_indexes[-i]], rem_len
                )
            rem_len -= len(sub_res)
            final = max_value + sub_res + final

            if rem_len == 0:
                return max_value * (max_count - i - 1) + final

    if rem_len != 0 and max_indexes[0] != 0:
        final = calculateJoltage(battery[: max_indexes[0]], rem_len) + final

    return final


if __name__ == "__main__":
    file_path = "practice.txt"
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    batteries = []
    with open(file_path, "r") as f:
        batteries = f.readlines()
        f.close()

    print(calculateTotalJoltage(batteries))
