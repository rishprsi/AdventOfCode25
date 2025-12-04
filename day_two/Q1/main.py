import sys


def find_invalids(file_path):
    try:
        ranges = []
        with open(file_path, "r") as f:
            file_str = f.read()
            ranges = file_str.split(",")

        total = 0
        for curr_range in ranges:
            total += decodeRange(curr_range)

        print("The sum is:", total)

    except Exception as e:
        raise Exception(e)


def decodeRange(curr_range):
    curr_range.strip()
    first, second = curr_range.split("-")
    first = first.strip()
    second = second.strip()
    print("The ranges are: ", first, second)
    if len(first) % 2 != 0 and len(second) % 2 != 0:
        print("sum 0")
        return 0
    if len(first) % 2 != 0:
        first = str(10 ** len(first))
    if len(second) % 2 != 0:
        second = str(10 ** len(second))

    half_len = len(first) // 2
    first_half = int(first[:half_len])
    first = int(first)
    second = int(second)
    curr_sum = 0

    full = int(str(first_half) * 2)
    while full <= second:
        if full >= first:
            # print("Adding the number", full)
            curr_sum += full
        first_half += 1
        full = int(str(first_half) * 2)
    print("sum", curr_sum)
    return curr_sum


if __name__ == "__main__":
    file_path = "practice.txt"
    if len(sys.argv) > 1:
        file_path = sys.argv[1]

    find_invalids(file_path)
