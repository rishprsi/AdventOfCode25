import sys


def calculateTotalJoltage(batteries):
    total = 0
    for battery in batteries:
        total += calculateJoltage(battery.strip())
        print("for battery: ", battery, total)
    return total


def calculateJoltage(battery):
    first = "0"
    second = "0"
    for cell in battery:
        if second > first:
            first, second = second, "0"
        if cell > second:
            second = cell

    return int(first + second)


if __name__ == "__main__":
    file_path = "practice.txt"
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    batteries = []
    with open(file_path, "r") as f:
        batteries = f.readlines()
        f.close()

    print(calculateTotalJoltage(batteries))
